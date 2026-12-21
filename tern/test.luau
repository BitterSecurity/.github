-- Loaded only by the isolated test harness after host.luau; `registered`
-- captures the same definitions that were registered with the real Tern API.
local doctor = registered.doctor
local quality = registered.quality
local validDoctor = '{"schema_version":1,"package":"portage","status":"warn","checks":[{"id":"running-binary","status":"pass"},{"id":"path-selection","status":"warn"},{"id":"sqlite-memory","status":"pass"}]}'
local validQuality = '{"schema_version":1,"status":"incomplete","checks":[{"id":"release","status":"pass","detail":"/secret/location"},{"id":"sdk","status":"untested","detail":"x"},{"id":"docs","status":"pass","detail":"x"},{"id":"install","status":"missing","detail":"x"},{"id":"benchmark","status":"pass","detail":"x"}]}'

local function capture(def, text, status)
    local state = def.open({}, nil)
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
