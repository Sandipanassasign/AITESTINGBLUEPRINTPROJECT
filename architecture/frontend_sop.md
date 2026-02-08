# Frontend SOP: Chat UI

## Goal
A clean, responsive interface for the user to interact with the Testcase Generator.

## Design
- **Layout**: 
    - Sidebar (optional, for history).
    - Main Chat Area (Messages list).
    - Input Area (Textarea + Send Button).
- **Styling**: Dark mode by default (developer focused). Clean typography.

## Logic (`script.js`)
- **Event**: On 'Send' click:
    1.  Get value from text area.
    2.  Append 'User' message to Chat Area.
    3.  Show 'Loading' indicator.
    4.  Fetch `POST /api/chat`.
    5.  Receive response.
    6.  Append 'System' message to Chat Area (render Markdown).

## Stack
- **HTML5**: Semantic structure.
- **CSS**: Vanilla or simple utility classes.
- **JS**: Vanilla ES6+.
