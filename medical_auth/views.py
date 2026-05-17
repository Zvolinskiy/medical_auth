from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count
from django.core.paginator import Paginator
from .models import Appointment

def dashboard_view(request):
    stats = Appointment.objects.values('status').annotate(total=Count('id'))
    
    status_mapping = {'pending': 'Ожидает', 'completed': 'Завершен', 'cancelled': 'Отменен'}
    
    chart_labels = [status_mapping.get(item['status'], item['status']) for item in stats]
    chart_data = [item['total'] for item in stats]

    search_query = request.GET.get('search_iin', '').strip()

    appointments_list = Appointment.objects.select_related('patient', 'doctor__user').order_by('-date')

    if search_query:
        appointments_list = appointments_list.filter(patient__iin__icontains=search_query)

    paginator = Paginator(appointments_list, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = {
            'appointments': [
                {
                    'id': app.id,
                    'patient_name': app.patient.fullname,
                    'patient_iin': app.patient.iin,
                    'doctor_name': f"{app.doctor.user.last_name} {app.doctor.user.first_name[0]}.",
                    'date': app.date.strftime('%d.%m.%Y %H:%M') if app.date else "—",
                    'status': status_mapping.get(app.status, app.status)
                } for app in page_obj
            ],
            'has_next': page_obj.has_next(),
            'has_previous': page_obj.has_previous(),
            'number': page_obj.number,
            'num_pages': paginator.num_pages,
        }
        return JsonResponse(data)

    return render(request, 'dashboard.html', {
        'page_obj': page_obj,
        'chart_labels': chart_labels,
        'chart_data': chart_data,
        'search_query': search_query
    })