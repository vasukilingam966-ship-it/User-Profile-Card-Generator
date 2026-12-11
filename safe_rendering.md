# Showing user text safely

The example is for a DIFFERENT feature (a comment list), so you can use the method in your card.

## The problem
```js
// UNSAFE: the browser reads the comment as HTML
item.innerHTML = `<b>${comment.author}</b>: ${comment.text}`;
```
If someone types <b>hi</b> it shows bold text. With other tags, a visitor's text could add images, links or
scripts to your page: this is called cross-site scripting (XSS).

## The fix: build elements, fill them with textContent
```js
const item = document.createElement("li");
const who = document.createElement("strong");
who.textContent = comment.author;          // shown exactly as typed
const text = document.createElement("span");
text.textContent = ": " + comment.text;
item.append(who, text);
list.append(item);
```

## Attributes and links
- Only set src or href after checking the address starts with https:// (the server checks too).
- `img.alt = name` (also text, not HTML).
- For links to other sites add `rel="noopener"` when using target="_blank".

## Test it
Type each of these into every field. The card must show them exactly as typed:
    <b>hi</b>        <h1>Big</h1>        Tom & Jerry <3
