import re
import random

class IAService:
    """Servicio de IA para consejos, apoyo y evaluación de riesgo"""
    
    CONSEJOS = {
        'violencia_fisica': {
            'emergencia': [
                "SI ESTAS EN PELIGRO INMEDIATO, LLAMA AL 911",
                "Busca un lugar seguro lejos del agresor",
                "Toma fotos de las lesiones si es posible",
                "Guarda mensajes o pruebas de la agresion"
            ],
            'apoyo': [
                "No estas solo. La violencia fisica NO es tu culpa",
                "Busca apoyo en vecinos de confianza",
                "Acude a un centro de salud para atencion medica",
                "La SLIM puede ayudarte con asesoria legal"
            ],
            'recursos': ["SLIM El Alto: 2-812345", "Defensoria de la Ninez"]
        },
        'violencia_psicologica': {
            'emergencia': [
                "Tu salud mental es IMPORTANTE",
                "No minimices tus sentimientos, son validos",
                "Si tienes pensamientos de autolesion, llama al 911"
            ],
            'apoyo': [
                "Habla con alguien de confianza",
                "Busca apoyo profesional: psicologos y terapeutas",
                "Escribe tus emociones, ayuda a procesarlas"
            ],
            'recursos': ["Linea de apoyo psicologico: 800-123-456"]
        },
        'violencia_sexual': {
            'emergencia': [
                "NO TE DUCHES NI CAMBIES DE ROPA si has sufrido una agresion sexual",
                "Acude a un centro de salud dentro de las 72 horas",
                "La atencion es GRATUITA y CONFIDENCIAL"
            ],
            'apoyo': [
                "NO ES TU CULPA. El agresor es el unico responsable",
                "Tienes derecho a decidir sobre tu cuerpo",
                "Hay profesionales que te creen y te ayudaran"
            ],
            'recursos': ["SLIM - Atencion a victimas", "Hospital de la Mujer - 24h"]
        },
        'acoso': {
            'emergencia': [
                "NO BORRES LAS PRUEBAS: mensajes, llamadas, correos",
                "Bloquea al acosador en todas tus redes sociales"
            ],
            'apoyo': [
                "El acoso NO es normal ni aceptable",
                "Guarda un registro detallado de cada incidente",
                "La ley protege a las victimas de acoso"
            ],
            'recursos': ["Linea contra el acoso: 800-333-444"]
        },
        'violencia_economica': {
            'emergencia': [
                "La violencia economica es un delito",
                "Tienes derecho a administrar tu propio dinero"
            ],
            'apoyo': [
                "Busca asesoria legal gratuita",
                "Elabora un plan financiero independiente"
            ],
            'recursos': ["Defensoria del Pueblo", "Programas de emprendimiento"]
        },
        'abandono': {
            'emergencia': [
                "No estas solo. El abandono duele, pero hay apoyo",
                "Si hay niños involucrados, protegelos"
            ],
            'apoyo': [
                "El abandono no define tu valor como persona",
                "Existen instituciones que te pueden ayudar"
            ],
            'recursos': ["Defensoria de la Ninez", "Hogares de acogida"]
        },
        'trata': {
            'emergencia': [
                "SI ESTAS SIENDO VICTIMA DE TRATA, LLAMA AL 911",
                "No confies en personas que te ofrecen trabajo facil"
            ],
            'apoyo': [
                "La trata de personas es un delito grave",
                "No estas solo, hay personas dispuestas a ayudarte"
            ],
            'recursos': ["Linea contra la Trata: 800-444-555"]
        },
        'violencia_digital': {
            'emergencia': [
                "NO BORRES LAS PRUEBAS: capturas de pantalla",
                "Bloquea al agresor en todas tus redes"
            ],
            'apoyo': [
                "La violencia digital es un delito",
                "Cambia tus contraseñas y ajusta tu privacidad"
            ],
            'recursos': ["Fiscalia de Delitos Informaticos"]
        },
        'bullying': {
            'emergencia': [
                "El bullying NO es normal, es violencia",
                "Habla con un adulto de confianza"
            ],
            'apoyo': [
                "No estas solo, muchas personas han pasado por esto",
                "La escuela tiene la obligacion de protegerte"
            ],
            'recursos': ["Defensoria de la Ninez"]
        },
        'discriminacion': {
            'emergencia': [
                "La discriminacion es un delito",
                "No permitas que nadie te haga sentir menos"
            ],
            'apoyo': [
                "Tu identidad es valiosa y merece respeto",
                "Existen leyes que protegen contra la discriminacion"
            ],
            'recursos': ["Defensoria del Pueblo"]
        }
    }

    URGENCIA_KEYWORDS = {
        'critico': ['muerte', 'matar', 'morir', 'sangre', 'desmayo', 'inconsciente', 'arma', 'violacion', 'secuestro', 'suicidio'],
        'alto': ['golpe', 'patada', 'empujon', 'quemadura', 'amenaza', 'miedo', 'panico', 'urgente', 'lesion'],
        'medio': ['grito', 'insulto', 'humillacion', 'control', 'celos', 'aislamiento', 'tristeza'],
        'bajo': ['molestia', 'incomodidad', 'discusion', 'desacuerdo']
    }

    FRASES_APOYO = [
        "Eres valiente por buscar ayuda",
        "No estas solo en esto",
        "Tu seguridad es lo mas importante",
        "Confia en ti mismo, puedes salir adelante",
        "Pedir ayuda es un acto de fortaleza",
        "Cada paso que das es un paso hacia la libertad",
        "Siempre hay salida, no importa cuanto tiempo lleves",
        "Tu voz es importante, merece ser escuchada",
        "Hay personas dispuestas a ayudarte",
        "No te rindas, cada dia es una nueva oportunidad"
    ]

    @staticmethod
    def analizar_urgencia(descripcion):
        """Analiza el nivel de urgencia basado en palabras clave"""
        descripcion = descripcion.lower()
        for nivel, palabras in IAService.URGENCIA_KEYWORDS.items():
            for palabra in palabras:
                if palabra in descripcion:
                    return nivel
        return 'medio'

    @staticmethod
    def obtener_consejos(tipo_incidente, nivel_urgencia='medio'):
        """Obtiene consejos según tipo de incidente"""
        if tipo_incidente not in IAService.CONSEJOS:
            return {
                'emergencia': ["No identificamos el tipo. Busca ayuda profesional."],
                'apoyo': ["Cuentanos mas sobre tu situacion."],
                'recursos': ["Linea de ayuda: 800-999-999"],
                'frase': random.choice(IAService.FRASES_APOYO)
            }
        
        consejos = IAService.CONSEJOS[tipo_incidente]
        frase = random.choice(IAService.FRASES_APOYO)
        
        if nivel_urgencia in ['critico', 'alto']:
            return {
                'emergencia': consejos['emergencia'][:3],
                'apoyo': consejos['apoyo'][:2],
                'recursos': consejos['recursos'][:2],
                'frase': f"ATENCION: {frase}"
            }
        
        return {
            'emergencia': consejos['emergencia'],
            'apoyo': consejos['apoyo'],
            'recursos': consejos['recursos'],
            'frase': frase
        }

    @staticmethod
    def generar_guia_accion(tipo_incidente, nivel_urgencia):
        """Genera guía paso a paso"""
        if nivel_urgencia in ['critico', 'alto']:
            return "Paso 1: Llama al 911 | Paso 2: Busca un lugar seguro | Paso 3: Acude a un centro de salud | Paso 4: Contacta a la SLIM | Paso 5: Busca apoyo de confianza"
        else:
            return "Paso 1: Respira profundo | Paso 2: Documenta la situacion | Paso 3: Busca apoyo de confianza | Paso 4: Busca informacion sobre recursos | Paso 5: Considera asesoria profesional"

    @staticmethod
    def evaluar_riesgo(respuestas):
        """Evalúa el nivel de riesgo basado en respuestas"""
        puntaje = 0
        if respuestas.get('amenaza'):
            puntaje += 2
        if respuestas.get('control'):
            puntaje += 1
        if respuestas.get('miedo'):
            puntaje += 1
        
        if puntaje >= 3:
            return 'RIESGO ALTO'
        elif puntaje >= 2:
            return 'RIESGO MEDIO'
        else:
            return 'RIESGO BAJO'

    @staticmethod
    def formatear_consejos(consejos):
        """Formatea los consejos para mostrarlos en HTML"""
        html = ""
        
        if consejos.get('emergencia'):
            html += "<div class='mb-2'><strong class='text-danger'>🚨 EMERGENCIA:</strong><br>"
            for item in consejos['emergencia']:
                html += f"• {item}<br>"
            html += "</div>"
        
        if consejos.get('apoyo'):
            html += "<div class='mb-2'><strong class='text-primary'>🤝 APOYO:</strong><br>"
            for item in consejos['apoyo']:
                html += f"• {item}<br>"
            html += "</div>"
        
        if consejos.get('recursos'):
            html += "<div class='mb-2'><strong class='text-success'>📞 RECURSOS:</strong><br>"
            for item in consejos['recursos']:
                html += f"• {item}<br>"
            html += "</div>"
        
        if consejos.get('frase'):
            html += f"<div class='mt-2 text-center'><em>✨ \"{consejos['frase']}\"</em></div>"
        
        return html