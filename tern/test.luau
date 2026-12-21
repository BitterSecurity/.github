-- Loaded only by the isolated test harness after host.luau; `registered`
-- captures the same definitions that were registered with the real Tern API.
local doctor = registered.doctor
local quality = registered.quality
local validDoctor = '{"schema_version":1,"package":"portage","status":"warn","checks":[{"id":"running-binary","status":"pass"},{"id":"path-selection","status":"warn"},{"id":"sqlite-memory","status":"pass"}]}'
local validQuality = '{"schema_version":1,"status":"incomplete","checks":[{"id":"release","status":"pass","detail":"/secret/location"},{"id":"sdk","status":"untested","detail":"x"},{"id":"docs","status":"pass","detail":"x"},{"id":"install","status":"missing","detail":"x"},{"id":"benchmark","status":"pass","detail":"x"}]}'

local function capture(def, text, status, program)
    local state = def.open({ program = program }, nil)
    for line in string.gmatch(text .. "\n", "(.-)\n") do def.line(state, { text = line }) end
    def.finish(state, status or 0)
    return state
end

local d = capture(doctor, validDoctor)
assert(d.report and d.report.status == "warn")
assert(doctor.view(d))
doctor.event(d, { ev = "action", act = "filter", value = "attention" }, nil)
assert(d.filter == "attention" and doctor.view(d))
doctor.event(d, { ev = "action", act = "sort", value = "status" }, nil)
assert(d.sort == "status" and doctor.view(d))
local q = capture(quality, validQuality)
assert(q.report and q.report.status == "incomplete")
assert(not string.find(tern.json.encode(quality.view(q)), "/secret/location", 1, true))
assert(not capture(doctor, validDoctor, 1).report)
assert(not capture(doctor, validDoctor .. " trailing").report)
assert(not capture(doctor, string.rep(" ", 65537) .. validDoctor).report)
assert(not capture(doctor, (string.gsub(validDoctor, '"package":"portage"', '"package":"other"'))).report)
assert(not capture(doctor, (string.gsub(validDoctor, '"status":"warn"', '"status":"pass"', 1))).report)
assert(not capture(doctor, (string.gsub(validDoctor, '"schema_version":1', '"schema_version":1,"schema_version":1'))).report)
assert(not capture(doctor, (string.gsub(validDoctor, '"schema_version":1', '"schema_version":1,"schema_\\u0076ersion":1'))).report)
assert(not capture(quality, validDoctor).report)
assert(not capture(quality, (string.gsub(validQuality, '"id":"sdk"', '"id":"docs"'))).report)
assert(not capture(quality, (string.gsub(validQuality, '"untested"', '"warn"'))).report)

local workspace = registered.workspace
local validWorkspace = '{"schema_version":1,"status":"attention","projects":[{"project":"docs","checkout":"checkout","tool_status":"pass","tools":[{"tool":"node","minimum":"20","status":"pass"}],"next_check":"secret command"},{"project":"portage","checkout":"missing","tool_status":"fail","tools":[{"tool":"cargo","minimum":"1.88","status":"old"}],"next_check":"secret command"}],"ci":[{"project":"portage","workflow":"native.yml","main_sha":"-","status":"unavailable"}]}'
local w = capture(workspace, validWorkspace, 1, "bitter")
assert(w.report and w.report.status == "attention")
assert(not string.find(tern.json.encode(workspace.view(w)), "secret command", 1, true))
workspace.event(w, { ev = "action", act = "filter", value = "attention" }, nil)
local filtered = tern.json.encode(workspace.view(w))
assert(not string.find(filtered, "docs", 1, true) and string.find(filtered, "portage", 1, true))
workspace.event(w, { ev = "action", act = "project", value = "2" }, nil)
local detail = tern.json.encode(workspace.view(w))
assert(string.find(detail, "cargo", 1, true) and string.find(detail, "native.yml", 1, true))
assert(not string.find(detail, "secret command", 1, true))
workspace.event(w, { ev = "action", act = "project", value = "999" }, nil)
assert(w.selected == 2)
assert(not capture(workspace, validWorkspace, 2, "bitter").report)
assert(not capture(workspace, validWorkspace, 1, "cat").report)
assert(capture(workspace, validWorkspace, 0, "cat").report)
assert(not capture(workspace, validWorkspace .. " trailing").report)
assert(not capture(workspace, string.rep(" ", 65537) .. validWorkspace).report)
assert(not capture(workspace, (string.gsub(validWorkspace, '"schema_version":1', '"schema_version":1,"schema_\\u0076ersion":1'))).report)
assert(not capture(workspace, (string.gsub(validWorkspace, '"project":"docs"', '"project":"<unsafe>"'))).report)
assert(not capture(workspace, (string.gsub(validWorkspace, '"status":"old"', '"status":"unknown"'))).report)
assert(not capture(workspace, (string.gsub(validWorkspace, '"project":"portage","workflow"', '"project":"other","workflow"'))).report)
assert(not capture(workspace, (string.gsub(validWorkspace, '"status":"attention"', '"status":"pass"', 1))).report)
local noCI = '{"schema_version":1,"status":"pass","projects":[{"project":".github","checkout":"checkout","tool_status":"pass","tools":[{"tool":"PIL","minimum":"","status":"pass"}],"next_check":"ignored"}]}'
local n = capture(workspace, noCI)
assert(n.report)
assert(not capture(workspace, noCI, 1, "bitter").report)
workspace.event(n, { ev = "action", act = "project", value = "1" }, nil)
assert(string.find(tern.json.encode(workspace.view(n)), "CI not included", 1, true))
