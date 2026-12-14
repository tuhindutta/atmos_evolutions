const fs = require('node:fs');
const source = fs.readFileSync('web/app.js', 'utf8');
const start = source.indexOf('function isActivityAtBottom(entries)');
const end = source.indexOf('function renderTraceEvent(feed, event)');
if (start < 0 || end < 0) throw new Error('Activity functions not found');

class Element {
  constructor(tag) {
    this.tagName = tag;
    this.children = [];
    this.listeners = {};
    this.scrollHeight = 0;
    this.clientHeight = 100;
    this._scrollTop = 0;
  }
  set scrollTop(value) {
    this._scrollTop = Math.min(value, Math.max(0, this.scrollHeight - this.clientHeight));
  }
  get scrollTop() { return this._scrollTop; }
  append(...nodes) {
    this.children.push(...nodes);
    if (this.className === 'activity-entries') this.scrollHeight = this.children.length * 100;
  }
  addEventListener(name, callback) { this.listeners[name] = callback; }
  setAttribute() {}
}
const document = { createElement: (tag) => new Element(tag) };
const messagesElement = new Element('main');
const extracted = source.slice(start, end);
const activity = new Function('document', 'messagesElement', 'ACTIVITY_BOTTOM_THRESHOLD', `${extracted}; return { createActivityFeed, addActivityCard };`)(document, messagesElement, 24);
const feed = activity.createActivityFeed();

activity.addActivityCard(feed, 'one');
activity.addActivityCard(feed, 'two');
if (feed.entries.scrollTop !== 100) throw new Error(`Expected to follow bottom at 100, got ${feed.entries.scrollTop}`);

feed.entries.scrollTop = 0;
feed.entries.listeners.scroll();
if (feed.followLatest) throw new Error('Scrolling upward should pause follow mode');
activity.addActivityCard(feed, 'three');
if (feed.entries.scrollTop !== 0) throw new Error('New activity should not jump the user from earlier content');

feed.entries.scrollTop = feed.entries.scrollHeight - feed.entries.clientHeight;
feed.entries.listeners.scroll();
if (!feed.followLatest) throw new Error('Reaching the bottom should resume follow mode');
activity.addActivityCard(feed, 'four');
if (feed.entries.scrollTop !== 300) throw new Error(`Expected to resume at bottom 300, got ${feed.entries.scrollTop}`);
console.log('PASS: follows new cards, pauses after upward scroll, resumes at bottom');
