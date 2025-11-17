import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Room


class WhiteboardConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.room_group_name = f'whiteboard_room_{self.room_id}'

        # Check if room exists
        room = await self.get_room(self.room_id)
        if not room:
            await self.close()
            return

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

        # Send current canvas state if available
        if room.canvas_data:
            await self.send(text_data=json.dumps({
                'type': 'load',
                'data': room.canvas_data
            }))

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    @database_sync_to_async
    def get_room(self, room_id):
        try:
            return Room.objects.get(id=room_id)
        except Room.DoesNotExist:
            return None

    @database_sync_to_async
    def save_canvas_state(self, canvas_data):
        try:
            room = Room.objects.get(id=self.room_id)
            room.canvas_data = canvas_data
            room.save()
        except Room.DoesNotExist:
            pass

    # Receive message from WebSocket
    async def receive(self, text_data):
        data = json.loads(text_data)
        message_type = data.get('type', 'draw')

        # Save canvas state if it's a full canvas update
        if message_type == 'canvas_save':
            canvas_data = data.get('data', '')
            await self.save_canvas_state(canvas_data)

        # Remove isLocal flag before broadcasting to other users
        broadcast_data = data.copy()
        broadcast_data.pop('isLocal', None)

        # Send message to room group (all users including sender, but sender should ignore)
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'whiteboard_message',
                'message': broadcast_data
            }
        )

    # Receive message from room group
    async def whiteboard_message(self, event):
        message = event['message']

        # Send message to WebSocket
        await self.send(text_data=json.dumps(message))

