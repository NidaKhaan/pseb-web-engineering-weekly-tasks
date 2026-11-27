# Web Engineering — Lecture 01
## Web Fundamentals, HTML, CSS & Development Tools

**Date:** 22 November 2026  
**Week:** 01  
**Lecture:** 01

---

## 1. Introduction to Web Engineering

Web engineering involves developing and maintaining websites and web applications.

### Basic Concepts

- **Website:** A collection of connected web pages available under a domain.
- **Web Application:** Interactive software delivered through a web browser.
- **Web-based Software:** Software accessed and used through the web.
- **Digital Products:** Products or services delivered through digital platforms.
- **Desktop Software:** Applications installed and executed on a computer.

Web technologies allow users to access websites and applications from different locations around the world.

### Web Page

A web page is a single document displayed through a web browser.

A browser interprets web technologies and renders their content into a visual and interactive interface.

Examples of browsers:
- Google Chrome
- Mozilla Firefox
- Microsoft Edge
- Safari

---

## 2. Website vs Webpage vs Web Application

### Webpage

A single document viewed through a browser.

**Example:** An About Us page.

### Website

A collection of connected webpages available under one domain.

**Example:** A university website containing Home, Admissions, Departments and Contact pages.

### Web Application

Interactive software delivered through the web.

**Examples:**
- Student Learning Management Systems (LMS)
- Online banking systems

| Concept | Meaning |
|---|---|
| Webpage | One individual page |
| Website | Collection of connected webpages |
| Web Application | Interactive software accessed through the web |

---

## 3. HTML — Structure of a Webpage

**HTML = HyperText Markup Language**

HTML defines the structure and content of a webpage.

It tells the browser what elements exist and how the content is organized.

### What HTML Provides

- Headings
- Paragraphs
- Images
- Links
- Forms
- Semantic structure

Think of HTML as the **skeleton of a webpage**.

### Basic HTML Example

```html
<!DOCTYPE html>
<html>
    <h1>Hello Web!</h1>
    <p>My page</p>
</html>
```

### Understanding the Example

- `<!DOCTYPE html>` declares the document as HTML5.
- `<html>` represents the root HTML element.
- `<h1>` defines a main heading.
- `<p>` defines a paragraph.

**Important:** HTML is a markup language, not a programming language.

### IDEs and Code Editors

An IDE or code editor provides an environment for writing and managing code.

Examples:
- Visual Studio Code
- Sublime Text

---

## 4. CSS — Presentation and Layout

**CSS = Cascading Style Sheets**

CSS controls how HTML elements look on a webpage.

Think of CSS as the **clothing and styling of a webpage**.

### What CSS Controls

- Colors
- Fonts
- Spacing
- Responsive layouts
- Animations
- Visual design

### CSS Example

```css
h1 {
    color: royalblue;
    font-size: 32px;
    text-align: center;
}
```

### Understanding CSS Selectors

In the example:

- `h1` is the selector.
- `color`, `font-size`, and `text-align` are properties.
- `royalblue`, `32px`, and `center` are property values.

The selector identifies which HTML elements should receive the specified styles.

---

## 5. JavaScript — Interactivity

JavaScript makes webpages interactive and allows them to respond to user actions.

Think of JavaScript as the **brain and behavior of a webpage**.

### What JavaScript Can Do

- Respond to button clicks.
- Validate forms.
- Update webpage content.
- Fetch data.

### JavaScript Example

```html
<button onclick="greet()">Hi</button>

<script>
    function greet() {
        alert("Hello, Student!");
    }
</script>
```

### Understanding the Example

1. A button is created using HTML.
2. The `onclick` event calls the `greet()` function.
3. JavaScript executes the function.
4. An alert displays the message.

---

## 6. Back-End Technologies

The back end handles server-side logic, databases and application processing.

### Popular Back-End Technologies

| Technology | Description |
|---|---|
| Node.js | JavaScript runtime used for server-side development |
| Express.js | Web framework for Node.js |
| Laravel | PHP web framework |
| PHP | Server-side scripting language |
| ASP.NET Core | Framework for building web applications |
| Django | Python web framework |
| FastAPI | Python framework for building APIs |

---

## 7. Databases

Databases store and organize application data.

### Relational Databases

Relational databases organize structured data into tables with relationships.

Examples:
- PostgreSQL
- MySQL

### NoSQL Databases

NoSQL databases support data models beyond the traditional relational table structure.

Example:
- MongoDB

---

## 8. Essential Development Tools

### Git — Version Control System

Git tracks changes made to source code over time.

**Main purposes:**
- Tracks code changes.
- Helps developers collaborate.
- Maintains project history.
- Allows developers to manage different versions.

### Docker — Containerization Tool

Docker packages an application and its dependencies into containers.

**Main purposes:**
- Packages applications with their dependencies.
- Helps applications run consistently across environments.
- Supports environment and dependency management.

---

## 9. Web Development Workflow

A simplified web development workflow:

1. Write code using an editor such as VS Code.
2. The browser renders the webpage.
3. The server processes requests when required.
4. The user interacts with the application.

This workflow connects the front end, back end and user experience.

---

## 10. Industry Trends

The lecture referenced the **Stack Overflow Developer Survey 2026**.

Topics highlighted in the notes:

- JavaScript remains widely used.
- Node.js and React are prominent web technologies.

**Source mentioned in lecture notes:** Stack Overflow Developer Survey 2026.

---

## 11. Your First Webpage — Classroom Activity

### Topics Covered

- Document structure
- Common HTML tags
- Links
- Images
- Forms

### Practice Resources

- [W3Schools](https://www.w3schools.com/)
- [freeCodeCamp](https://www.freecodecamp.org/)

### Activity

Practice HTML and CSS in detail and build small projects to gain hands-on experience.

---

## 12. Quick Revision

| Technology / Concept | Purpose |
|---|---|
| HTML | Structure — skeleton |
| CSS | Styling and layout — clothing |
| JavaScript | Interactivity and behavior — brain |
| Browser | Runs and displays webpages |
| HTTPS | Secure communication protocol |
| Website | Collection of webpages |
| Webpage | Single document |
| IDE | Tool for writing and managing code |
| Git | Version control |
| Docker | Containerization |
| Database | Stores and organizes data |

---

## Key Takeaways

- HTML defines webpage structure.
- CSS controls presentation and layout.
- JavaScript adds interactivity.
- Browsers render webpages for users.
- Back-end technologies handle server-side processing.
- Databases store application information.
- Git tracks changes in software projects.
- Docker helps package applications and dependencies.

---

**End of Lecture 01 Notes**
