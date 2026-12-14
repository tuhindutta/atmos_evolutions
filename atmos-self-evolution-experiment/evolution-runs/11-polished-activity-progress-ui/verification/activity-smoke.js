const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

class Element {
  constructor(tag) {
    this.tagName = tag;
    this.children = [];
    this.attributes = {};
    this.classList = { add: (...names) => { this.classes = [...(this.classes || []), ...names]; } };
    this.textContent = "";
    this.hidden = false;
  }
  append(...nodes) { this.children.push(...nodes); }
  setAttribute(name, value) { this.attributes[name] = value; }
  querySelector(selector) {
    if (selector === ".activity-title") return this.children.find((child) => child.className === "activity-title");
    return null;
  }
}
const document = { createElement: (tag) => new Element(tag) };
const messagesElement = new Element("main");
const conversation = { scrollTop: 0, scrollHeight: 100 };
const source = fs.readFileSync("web/app.js", "utf8");
const start = source.indexOf("function formatTraceValue(value)");
const end = source.indexOf("function showMessages(messages)");
assert(start >= 0 && end > start, "activity renderer functions found");
const sandbox = { document, messagesElement, conversation };
vm.runInNewContext(source.slice(start, end), sandbox);
const activity = sandbox.createActivityFeed();
assert.equal(activity.feed.tagName, "details");
assert.equal(activity.feed.hidden, true, "trace disclosure starts hidden until it contains activity");
assert.equal("open" in activity.feed.attributes, false, "trace disclosure is collapsed by default");
assert.equal(activity.progress.hidden, true, "empty progress stays hidden");
assert.equal(activity.progressStatus.attributes.role, "status");
assert.equal(activity.progressEntries.attributes.role, "log");
assert.equal(activity.progressEntries.attributes["aria-live"], "polite");
sandbox.renderTraceEvent(activity, { type: "progress", message: "Checking files" });
assert.equal(activity.progress.hidden, false, "progress appears when an update arrives");
assert.equal(activity.progressEntries.children.length, 1);
assert.equal(activity.progressEntries.children[0].children[1].textContent, "Checking files");
assert.equal(activity.feed.hidden, true, "progress does not open or expose detailed trace");
sandbox.renderTraceEvent(activity, { type: "tool_start", run_id: "r1", name: "shell", input: "pwd" });
assert.equal(activity.feed.hidden, false, "trace disclosure appears when detailed activity exists");
assert.equal("open" in activity.feed.attributes, false, "trace remains collapsed after tool activity");
assert.match(activity.summary.textContent, /1 event/);
console.log("PASS: progress is separate and visible; trace details remain collapsed; live announcements are configured.");
