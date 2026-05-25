from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AdmissionForm, ContactForm

def home(request):
    stats = [
        {'num': '1,200+', 'label': 'Students Enrolled'},
        {'num': '95%', 'label': 'University Placement'},
        {'num': '48', 'label': 'Expert Educators'},
        {'num': '30 Yrs', 'label': 'of Excellence'},
    ]
    highlights = [
        {'icon': '🏆', 'title': 'Award-Winning Curriculum', 'desc': 'IB-aligned programs recognised by leading universities worldwide.'},
        {'icon': '💻', 'title': 'Tech-Integrated Learning', 'desc': '1:1 device program, coding labs, and a dedicated STEM centre.'},
        {'icon': '🌍', 'title': 'Global Perspective', 'desc': 'Exchange programs with partner schools across 18 countries.'},
        {'icon': '🎨', 'title': 'Arts & Culture', 'desc': 'Performing arts, visual arts, and a 400-seat auditorium.'},
        {'icon': '⚽', 'title': 'Sports Excellence', 'desc': '20+ sports clubs, Olympic-size pool, and championship teams.'},
        {'icon': '🤝', 'title': 'Holistic Wellbeing', 'desc': 'Dedicated counsellors, mindfulness programs, and pastoral care.'},
    ]
    testimonials = [
        {'name': 'Jennifer Walsh', 'role': 'Parent, Grade 8', 'text': "Bright Academy has transformed our daughter's love for learning. The teachers genuinely care about each student's growth. Exceptional school in every way."},
        {'name': 'Marcus Thompson', 'role': 'Alumni, Class of 2022', 'text': 'The skills I gained here prepared me perfectly for Oxford. Bright Academy doesn\'t just teach — it builds character and critical thinkers.'},
        {'name': 'Priya Mehta', 'role': 'Parent, Grade 5 & 10', 'text': 'Both our children thrive here. The balance of academics, arts, and sport is exactly what growing minds need. We couldn\'t be happier.'},
    ]
    return render(request, 'academy/home.html', {'stats': stats, 'highlights': highlights, 'testimonials': testimonials})

def courses(request):
    programs = [
        {
            'level': 'Early Years',
            'age': 'Ages 3–5',
            'icon': '🌱',
            'color': '#F59E0B',
            'desc': 'Play-based learning that nurtures curiosity, creativity, and foundational social skills in a safe, stimulating environment.',
            'subjects': ['Phonics & Early Literacy', 'Numbers & Patterns', 'Creative Arts', 'Music & Movement', 'Social Skills', 'Nature Exploration'],
            'hours': 'Mon–Fri, 8:00 AM – 1:00 PM',
            'class_size': 'Max 15 students',
        },
        {
            'level': 'Primary School',
            'age': 'Grades 1–6 (Ages 6–12)',
            'icon': '📚',
            'color': '#10B981',
            'desc': 'A rich, inquiry-based curriculum developing strong foundations in literacy, numeracy, science, and the arts.',
            'subjects': ['English Language Arts', 'Mathematics', 'Science & Technology', 'Social Studies', 'Physical Education', 'Visual Arts', 'Music', 'Second Language'],
            'hours': 'Mon–Fri, 7:45 AM – 3:15 PM',
            'class_size': 'Max 22 students',
        },
        {
            'level': 'Middle School',
            'age': 'Grades 7–9 (Ages 12–15)',
            'icon': '🔭',
            'color': '#6366F1',
            'desc': 'Transitional learning that deepens subject knowledge while building independence, research skills, and resilience.',
            'subjects': ['Advanced English', 'Algebra & Geometry', 'Biology, Chemistry & Physics', 'World History', 'Computer Science', 'Drama & Debate', 'Foreign Languages', 'Design Technology'],
            'hours': 'Mon–Fri, 7:45 AM – 3:30 PM',
            'class_size': 'Max 24 students',
        },
        {
            'level': 'Secondary School',
            'age': 'Grades 10–12 (Ages 15–18)',
            'icon': '🎓',
            'color': '#EF4444',
            'desc': 'Rigorous pre-university preparation with IB, AP, and A-Level pathways. University counselling from Grade 10.',
            'subjects': ['IB Diploma Programme', 'Advanced Placement (AP)', 'Extended Essay & TOK', 'University Counselling', 'Leadership & Service', 'Capstone Research Project'],
            'hours': 'Mon–Fri, 7:30 AM – 3:45 PM',
            'class_size': 'Max 20 students',
        },
        {
            'level': 'Summer Enrichment',
            'age': 'Ages 6–16',
            'icon': '☀️',
            'color': '#F97316',
            'desc': 'Six weeks of themed camps blending academic enrichment, creative projects, and outdoor adventures.',
            'subjects': ['Robotics & AI', 'Creative Writing Workshop', 'Visual Arts Studio', 'Sports Academy', 'STEM Investigations', 'Leadership Camp'],
            'hours': 'June 23 – August 1',
            'class_size': 'Max 18 per camp',
        },
        {
            'level': 'Online Learning',
            'age': 'Grades 3–12',
            'icon': '🌐',
            'color': '#0EA5E9',
            'desc': 'Fully accredited online classes with live instruction, small groups, and the same rigorous Bright Academy standard.',
            'subjects': ['Live Virtual Classes', 'Recorded Lessons Library', 'Online Tutoring', 'Digital Portfolio', 'Virtual Clubs', 'Remote Exams & Assessment'],
            'hours': 'Flexible scheduling',
            'class_size': 'Max 12 students',
        },
    ]
    return render(request, 'academy/courses.html', {'programs': programs})

def admissions(request):
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "🎉 Enquiry received! Our admissions team will contact you within 2 business days.")
            return redirect('admissions_success')
    else:
        form = AdmissionForm()
    steps = [
        {'num': '01', 'title': 'Submit Enquiry', 'desc': 'Complete the online enquiry form below.'},
        {'num': '02', 'title': 'Assessment', 'desc': 'Student assessment and portfolio review.'},
        {'num': '03', 'title': 'Interview', 'desc': 'Warm welcome meeting with the principal.'},
        {'num': '04', 'title': 'Offer Letter', 'desc': 'Receive your official admission offer.'},
    ]
    return render(request, 'academy/admissions.html', {'form': form, 'steps': steps})

def admissions_success(request):
    return render(request, 'academy/admissions_success.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "📬 Message sent! We'll get back to you within 24 hours.")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'academy/contact.html', {'form': form})
