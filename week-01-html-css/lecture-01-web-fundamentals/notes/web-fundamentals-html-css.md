# Web Engineering — Lecture 01
## Web Fundamentals, HTML, CSS & Development Tools

**Date:** 22 November 2026  
**Week:** 01  
**Lecture:** 01

---

## 1. Introduction to Web Engineering

Web engineering is the process of designing, developing, testing, deploying, and maintaining websites and web applications.

### Basic Concepts

| Concept | Description |
|---|---|
| Webpage | A single document displayed in a browser. |
| Website | A collection of related webpages under a domain. |
| Web Application | Interactive software accessed through a browser. |
| Desktop Software | Software installed and executed on a computer. |
| Digital Product | A product or service delivered through digital platforms. |

### How the Web Works

1. A user enters a URL or clicks a link.
2. The browser sends an HTTP/HTTPS request.
3. A web server processes the request.
4. The server returns a response.
5. The browser displays the resulting content.

```mermaid
flowchart TD
    A[User] --> B[Web Browser]
    B -->|HTTP Request| C[Web Server]
    C --> D[Application Logic]
    D --> E[(Database)]
    E --> D
    D --> C
    C -->|HTTP Response| B
    B --> F[Rendered Webpage]
```

Examples of browsers: Chrome, Firefox, Edge, Safari.

---

## 2. Front-End vs Back-End Development

| Front End | Back End |
|---|---|
| User-facing part of an application | Server-side application logic |
| Handles interface and interaction | Handles processing and data |
| Runs primarily in the browser | Runs on a server |
| HTML, CSS, JavaScript | Python, PHP, Java, Node.js |

A full-stack developer works with both front-end and back-end technologies.

---

## 3. HTML — Structure of a Webpage

**HTML = HyperText Markup Language**

HTML defines the structure and meaning of webpage content.

It provides:
- Headings and paragraphs
- Images and links
- Lists and tables
- Forms
- Semantic page structure

Think of HTML as the skeleton of a webpage.

### Basic HTML5 Document

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My First Webpage</title>
</head>
<body>
    <h1>Hello Web!</h1>
    <p>My first webpage.</p>
</body>
</html>
```

### Understanding the Structure

| Element | Purpose |
|---|---|
| `<!DOCTYPE html>` | Declares an HTML5 document. |
| `<html>` | Root element of the document. |
| `<head>` | Contains metadata and page information. |
| `<meta>` | Provides document metadata. |
| `<title>` | Sets the browser tab title. |
| `<body>` | Contains visible webpage content. |
| `<h1>` | Defines a main heading. |
| `<p>` | Defines a paragraph. |

**Important:** HTML is a markup language, not a programming language.

---

## 4. CSS — Presentation and Layout

**CSS = Cascading Style Sheets**

CSS controls the appearance and layout of HTML elements.

It controls:
- Colors and backgrounds
- Fonts and text formatting
- Margins and padding
- Layout and positioning
- Responsive design
- Transitions and animations

Think of CSS as the clothing and styling of a webpage.

### CSS Example

```css
h1 {
    color: royalblue;
    font-size: 32px;
    text-align: center;
}
```

### CSS Rule Breakdown

| Part | Meaning |
|---|---|
| `h1` | Selector |
| `color` | Property |
| `royalblue` | Property value |
| `font-size` | Property |
| `32px` | Property value |

### CSS Syntax

```css
selector {
    property: value;
}
```

---

## 5. JavaScript — Interactivity

JavaScript adds behavior and interactivity to webpages.

It can:
- Respond to button clicks.
- Validate forms.
- Update webpage content.
- Fetch information from servers.
- Handle user interactions.

Think of JavaScript as the behavior or brain of a webpage.

### JavaScript Example

```html
<button onclick="greet()">Say Hello</button>

<script>
    function greet() {
        alert("Hello, Student!");
    }
</script>
```

### How It Works

1. HTML creates the button.
2. The `onclick` event detects a click.
3. JavaScript calls the `greet()` function.
4. An alert displays the message.

### How HTML, CSS and JavaScript Work Together

```mermaid
flowchart TD
    A[HTML: Structure] --> D[Complete Webpage]
    B[CSS: Presentation] --> D
    C[JavaScript: Behavior] --> D
```

| Technology | Responsibility | Analogy |
|---|---|---|
| HTML | Structure | Skeleton |
| CSS | Appearance | Clothing |
| JavaScript | Behavior | Brain |

---

## 6. Back-End Technologies

The back end handles server-side processing, business logic, authentication, and database operations.

| Technology | Description |
|---|---|
| Node.js | JavaScript runtime for server-side development. |
| Express.js | Web framework for Node.js. |
| Laravel | PHP web framework. |
| PHP | Server-side scripting language. |
| ASP.NET Core | Framework for building web applications. |
| Django | Python web framework. |
| FastAPI | Python framework commonly used to build APIs. |

---

## 7. Databases

A database stores, organizes, and manages application data.

### Relational Databases (SQL)

Relational databases organize structured information into tables with relationships.

Examples:
- MySQL
- PostgreSQL

### NoSQL Databases

NoSQL databases support data models beyond traditional relational tables, including document and key-value structures.

Example:
- MongoDB

| SQL | NoSQL |
|---|---|
| Relational data model | Multiple data models |
| Tables, rows and columns | Documents, key-value pairs, etc. |
| Often uses predefined schemas | Often supports flexible schemas |
| MySQL, PostgreSQL | MongoDB |

---

## 8. Essential Development Tools

### IDE and Code Editor

An IDE (Integrated Development Environment) combines code editing with additional development tools such as debugging and build support.

A code editor primarily focuses on writing and editing code, often with extensions for additional capabilities.

Examples:
- Visual Studio Code
- Sublime Text

### Git — Version Control

Git tracks changes in source code over time.

Main purposes:
- Tracks code changes.
- Maintains project history.
- Supports collaboration.
- Helps manage different versions.

### Docker — Containerization

Docker packages applications and their dependencies into containers.

Main purposes:
- Consistent application environments.
- Easier dependency management.
- Portable development and deployment.

---

## 9. Web Development Workflow

A simplified web development workflow:

```mermaid
flowchart TD
    A[Plan Application] --> B[Write HTML]
    B --> C[Style with CSS]
    C --> D[Add JavaScript]
    D --> E[Connect Back End]
    E --> F[Connect Database]
    F --> G[Test Application]
    G --> H[Deploy Application]
```

This workflow connects the interface, server-side processing, data storage, and user experience.

---

## 10. Industry Trends and Learning Resources

The lecture referenced the Stack Overflow Developer Survey 2026.

Topics highlighted in the lecture notes:
- JavaScript is widely used.
- Node.js and React are prominent web technologies.

For independent verification and further research:

- [Stack Overflow Developer Survey](https://survey.stackoverflow.co/)
- [W3Schools](https://www.w3schools.com/)
- [freeCodeCamp](https://www.freecodecamp.org/)

---

## 11. Classroom Activity — First Webpage

### Topics Practiced
- HTML document structure
- Common HTML tags
- Hyperlinks
- Images
- Forms
- Basic CSS styling

### Learning Objective

Build a simple webpage using HTML and CSS, then experiment with different elements and styles.

---

## 12. Quick Revision

| Concept | Purpose |
|---|---|
| HTML | Defines webpage structure |
| CSS | Controls presentation and layout |
| JavaScript | Adds interactivity |
| Browser | Requests and renders web content |
| HTTP | Protocol for web communication |
| HTTPS | HTTP secured using encryption |
| Website | Collection of related webpages |
| Webpage | Individual web document |
| IDE | Integrated development environment |
| Git | Version control |
| Docker | Containerization |
| Database | Stores and manages information |
| Front End | User-facing application layer |
| Back End | Server-side application layer |

---

## Key Takeaways

- Web engineering covers the complete lifecycle of web applications.
- HTML provides structure and semantic meaning.
- CSS controls presentation and layout.
- JavaScript adds interactive behavior.
- Front-end and back-end technologies work together.
- Databases store and manage application information.
- Git tracks development history.
- Docker helps package applications consistently.

---

**End of Lecture 01 Notes**
