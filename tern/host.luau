-- Command lenses intentionally render only fixed labels and validated statuses.
-- The original stream remains available in Tern's Raw view and Copy action.
local ui = tern.ui
local MAX_BYTES = 65536

local definitions = {
    doctor = {
        title = "Portage doctor",
        labels = { ["running-binary"] = "Running binary", ["path-selection"] = "PATH selection", ["sqlite-memory"] = "In-memory SQLite" },
        order = { "running-binary", "path-selection", "sqlite-memory" },
    },
    quality = {
        title = "Cybertron quality",
        labels = { release = "Signed release policy", sdk = "SDK feature matrix", docs = "Documentation", install = "Installation", benchmark = "Resource benchmark" },
        order = { "release", "sdk", "docs", "install", "benchmark" },
    },
}
local severity = { pass = 0, missing = 1, untested = 1, warn = 1, fail = 2 }
local allowed = {
    doctor = {
        ["running-binary"] = { pass = true, fail = true },
        ["path-selection"] = { pass = true, warn = true },
        ["sqlite-memory"] = { pass = true, fail = true },
    },
    quality = {
        release = { pass = true, fail = true, missing = true },
        sdk = { pass = true, fail = true, untested = true, missing = true },
        docs = { pass = true, fail = true, missing = true },
        install = { pass = true, fail = true, warn = true, missing = true },
        benchmark = { pass = true, fail = true, untested = true, missing = true },
    },
}

-- JSON decoders commonly accept duplicate object keys. Reject them, including
-- equivalent escaped spellings, before trusting any decoded field.
local function unique_keys(text)
    local stack, i = {}, 1
    while i <= #text do
        local c = string.sub(text, i, i)
        if c == "{" then
            table.insert(stack, {})
        elseif c == "[" then
            table.insert(stack, false)
        elseif c == "}" or c == "]" then
            table.remove(stack)
        elseif c == '"' then
            local start = i
            i += 1
            while i <= #text do
                local char = string.sub(text, i, i)
                if char == "\\" then i += 2
                elseif char == '"' then break
                else i += 1 end
            end
            local nextPos = string.find(text, "%S", i + 1)
            if nextPos and string.sub(text, nextPos, nextPos) == ":" then
                local keys = stack[#stack]
                if type(keys) ~= "table" then return false end
                local ok, key = pcall(tern.json.decode, string.sub(text, start, i))
                if not ok or keys[key] then return false end
                keys[key] = true
            end
        end
        i += 1
    end
    return true
end

local function decode_report(kind, text)
    local ok, report = pcall(tern.json.decode, text)
    if not ok or not unique_keys(text) or type(report) ~= "table" or report.schema_version ~= 1 or type(report.checks) ~= "table" then return nil end
    local def = definitions[kind]
    if kind == "doctor" and report.package ~= "portage" then return nil end
    if #report.checks ~= #def.order then return nil end
    local found, worst, allPass = {}, 0, true
    for _, item in ipairs(report.checks) do
        if type(item) ~= "table" or type(item.id) ~= "string" or not def.labels[item.id]
            or found[item.id] or type(item.status) ~= "string" or severity[item.status] == nil then return nil end
        if not allowed[kind][item.id][item.status] then return nil end
        if kind == "quality" and type(item.detail) ~= "string" then return nil end
        found[item.id] = item.status
        worst = math.max(worst, severity[item.status])
        allPass = allPass and item.status == "pass"
    end
    for _, id in ipairs(def.order) do if not found[id] then return nil end end
    local expected = if kind == "doctor" then (if worst == 2 then "fail" elseif worst == 1 then "warn" else "pass")
        else (if worst == 2 then "fail" elseif allPass then "pass" else "incomplete")
    if report.status ~= expected then return nil end
    return { status = expected, checks = found }
end

local function chip(label, active, action)
    local node = ui.badge(label, if active then "accent" else "muted")
    local props = node.p or {}
    props.actions = { click = action }
    node.p = props
    return node
end

local function lens(kind)
    return {
        open = function(_run, _cx)
            return { lines = {}, size = 0, overflow = false, report = nil, filter = "all", sort = "default" }
        end,
        line = function(state, line)
            state.size += #line.text + 1
            if state.size > MAX_BYTES then
                state.overflow = true
                state.lines = {}
            elseif not state.overflow then
                table.insert(state.lines, line.text)
            end
        end,
        finish = function(state, status)
            -- cat must succeed: partial output is not a report.
            if status == 0 and not state.overflow then
                state.report = decode_report(kind, table.concat(state.lines, "\n"))
            end
            state.lines = {}
        end,
        view = function(state)
            local report = state.report
            if not report then return nil end
            local def = definitions[kind]
            local ids = table.clone(def.order)
            if state.sort == "status" then
                table.sort(ids, function(a, b)
                    local x, y = severity[report.checks[a]], severity[report.checks[b]]
                    if x == y then return def.labels[a] < def.labels[b] end
                    return x > y
                end)
            end
            local rows = {}
            for _, id in ipairs(ids) do
                local status = report.checks[id]
                if state.filter == "all" or status ~= "pass" then
                    table.insert(rows, { { ui.span(def.labels[id]) }, { ui.span(status, if status == "fail" then "error" elseif status == "pass" then "success" else "warning") } })
                end
            end
            local body = {
                ui.row({ ui.text({ ui.span(def.title, "strong"), ui.span("  " .. report.status, "muted") }),
                    chip("All", state.filter == "all", "filter=all"),
                    chip("Needs attention", state.filter == "attention", "filter=attention"),
                    chip("Report order", state.sort == "default", "sort=default"),
                    chip("By status", state.sort == "status", "sort=status") }),
                ui.text({ ui.span("Reported results only; not a release approval.", "muted") }),
            }
            if #rows == 0 then
                table.insert(body, ui.text({ ui.span("No checks need attention.", "muted") }))
            else
                table.insert(body, ui.table({ { id = "check", head = "Check", grow = 1 }, { id = "status", head = "Status" } }, rows))
            end
            return ui.col(body)
        end,
        event = function(state, ev, _cx)
            if ev.ev ~= "action" then return end
            if ev.act == "filter" and (ev.value == "all" or ev.value == "attention") then state.filter = ev.value end
            if ev.act == "sort" and (ev.value == "default" or ev.value == "status") then state.sort = ev.value end
        end,
    }
end

tern.lens.define("doctor", lens("doctor"))
tern.lens.define("quality", lens("quality"))
