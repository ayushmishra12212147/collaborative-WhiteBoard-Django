# Collaborative Whiteboard

A simple collaborative online whiteboard built with Django and WebSockets, allowing multiple users to create rooms, share links, and collaborate in real-time.

## Features

- 🏠 **Room-based collaboration** - Create rooms and share links
- 🎨 **Real-time collaborative drawing** - Multiple users can draw simultaneously in the same room
- 💾 **Save and load drawings** - Save your work and load it later
- 🖊️ **Pen and eraser tools** - Switch between drawing and erasing
- 🎨 **Color picker and brush size control** - Customize your drawing tools
- 🔗 **Share links** - Copy and share room links with others

## Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

4. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

5. **Access the application:**
   Open your browser and go to `http://localhost:8000`

## Usage

### Creating a Room

1. Go to the home page (`http://localhost:8000`)
2. Enter a room name
3. Click "Create Room"
4. Copy the share link from the header and share it with others

### Using the Whiteboard

- **Draw:** Click and drag on the canvas to draw
- **Clear:** Click the "Clear" button to erase the entire canvas
- **Change Color:** Use the color picker to select a drawing color
- **Adjust Size:** Use the slider to change brush size
- **Switch Tools:** Select between Pen and Eraser
- **Save:** Enter a name and click "Save" to save your drawing
- **Load:** Click "Load" on any saved drawing to restore it

### Collaborating

- Share the room link with others
- Anyone with the link can join and draw in real-time
- All users in the same room see each other's drawings instantly
- The canvas state is automatically saved and synced

## Technical Stack

- **Backend:** Django 4.2
- **Real-time:** Django Channels with WebSockets
- **Database:** SQLite (default Django database)
- **Frontend:** HTML5 Canvas with vanilla JavaScript

## Project Structure

```
CollaborativeWhiteBoard/
├── manage.py
├── requirements.txt
├── whiteboard_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── whiteboard/
    ├── models.py
    ├── views.py
    ├── consumers.py
    ├── routing.py
    └── templates/
        └── whiteboard/
            ├── home.html
            └── room.html
```

