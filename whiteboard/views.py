from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Room, Drawing


def home_view(request):
    return render(request, 'whiteboard/home.html')


def room_view(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    context = {
        'room': room,
        'room_url': request.build_absolute_uri()
    }
    return render(request, 'whiteboard/room.html', context)


@csrf_exempt
def create_room(request):
    if request.method == 'POST':
        try:
            # Parse JSON from request body
            body = request.body
            if isinstance(body, bytes):
                body = body.decode('utf-8')
            
            if not body:
                return JsonResponse({
                    'success': False,
                    'error': 'Empty request body'
                }, status=400)
            
            data = json.loads(body)
            name = data.get('name', 'Untitled Room')
            
            room = Room.objects.create(name=name)
            
            return JsonResponse({
                'success': True,
                'room_id': str(room.id),
                'room_url': f'/room/{room.id}/'
            })
        except json.JSONDecodeError as e:
            return JsonResponse({
                'success': False,
                'error': f'Invalid JSON: {str(e)}'
            }, status=400)
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=400)
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


@csrf_exempt
def save_drawing(request, room_id):
    if request.method == 'POST':
        try:
            room = get_object_or_404(Room, id=room_id)
            data = json.loads(request.body)
            name = data.get('name', 'Untitled Drawing')
            drawing_data = data.get('data', '[]')

            drawing = Drawing.objects.create(
                room=room,
                name=name,
                data=drawing_data
            )

            return JsonResponse({
                'success': True,
                'id': drawing.id,
                'message': 'Drawing saved successfully'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=400)

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


def list_drawings(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    drawings = Drawing.objects.filter(room=room).order_by('-updated_at')
    drawings_list = [
        {
            'id': d.id,
            'name': d.name,
            'created_at': d.created_at.isoformat(),
            'updated_at': d.updated_at.isoformat()
        }
        for d in drawings
    ]
    return JsonResponse({'drawings': drawings_list})


@csrf_exempt
def load_drawing(request, drawing_id):
    try:
        drawing = Drawing.objects.get(id=drawing_id)
        return JsonResponse({
            'success': True,
            'id': drawing.id,
            'name': drawing.name,
            'data': drawing.data
        })
    except Drawing.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'Drawing not found'
        }, status=404)


@csrf_exempt
def delete_drawing(request, drawing_id):
    if request.method == 'DELETE':
        try:
            drawing = Drawing.objects.get(id=drawing_id)
            drawing.delete()
            return JsonResponse({
                'success': True,
                'message': 'Drawing deleted successfully'
            })
        except Drawing.DoesNotExist:
            return JsonResponse({
                'success': False,
                'error': 'Drawing not found'
            }, status=404)

    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)

