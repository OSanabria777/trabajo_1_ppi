from django.shortcuts import render


def index(request):
    context = {
        'nombre': 'Oscar Josué Sanabria',
        'titulo': 'Carta de Presentacion - Oscar Sanabria',
        'descripcion': (
            'Soy Oscar Josué Sanabria Pineda, Técnico en Laboratorio Clínico y estudiante de Ingeniería en Sistemas Computacionales. '
            'Me interesa la tecnología, el desarrollo de software y el aprendizaje continuo, buscando aplicar mis conocimientos '
            'para contribuir a proyectos innovadores y al crecimiento profesional.'
        ),
        'skills': [ 'Inglés Básico', 'Facilidad de aprendizaje', 'Trabajo en equipo', 'Trabajo bajo presión', 'Responsabilidad', 'Proactividad', 'Comunicación efectiva', 'Organización y planificación', 'Adaptabilidad' ],
        'contact': {
            'email': '95826891oscar@gmail.com',
            'location': 'Santa Rosa de Copán, Honduras',
            'phone': '+504 9596-7575',
        },
        'estudiante': 'Oscar Josué Sanabria Pineda',
        'cuenta': '119450109',
        'curso': 'Programación de Internet II',
        'catedratico': 'Isarel Aguilar',
    }
    return render(request, 'presentacion/index.html', context)
