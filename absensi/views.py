from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib.auth import logout
import csv
from datetime import date

from .models import Attendance
from .forms import AttendanceForm, RegisterForm, EditProfileForm


# REGISTER
def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

    else:

        form = RegisterForm()

    return render(request,
                  'register.html',
                  {'form': form})


# DASHBOARD
@login_required
def dashboard(request):

    if request.user.is_superuser:

        total_user = User.objects.count()

        hadir = Attendance.objects.filter(
            status='Hadir'
        ).count()

        izin = Attendance.objects.filter(
            status='Izin'
        ).count()

        sakit = Attendance.objects.filter(
            status='Sakit'
        ).count()

        alfa = Attendance.objects.filter(
            status='Alfa'
        ).count()

        terbaru = Attendance.objects.all().order_by('-id')[:5]

        context = {

            'total_user': total_user,

            'hadir': hadir,
            'izin': izin,
            'sakit': sakit,
            'alfa': alfa,

            'terbaru': terbaru,
        }

        return render(request,
                      'admin_dashboard.html',
                      context)

    else:

        hadir = Attendance.objects.filter(
            user=request.user,
            status='Hadir'
        ).count()

        izin = Attendance.objects.filter(
            user=request.user,
            status='Izin'
        ).count()

        sakit = Attendance.objects.filter(
            user=request.user,
            status='Sakit'
        ).count()

        alfa = Attendance.objects.filter(
            user=request.user,
            status='Alfa'
        ).count()

        terbaru = Attendance.objects.filter(
            user=request.user
        ).order_by('-id')[:5]

        context = {

            'hadir': hadir,
            'izin': izin,
            'sakit': sakit,
            'alfa': alfa,

            'terbaru': terbaru,
        }

        return render(request,
                      'user_dashboard.html',
                      context)

# RIWAYAT ABSENSI USER
@login_required
def riwayat_absensi(request):

    data = Attendance.objects.filter(
        user=request.user
    ).order_by('-tanggal')

    context = {

        'data': data,

        'total_hadir': Attendance.objects.filter(
            user=request.user,
            status='Hadir'
        ).count(),

        'total_izin': Attendance.objects.filter(
            user=request.user,
            status='Izin'
        ).count(),

        'total_sakit': Attendance.objects.filter(
            user=request.user,
            status='Sakit'
        ).count(),

        'total_alfa': Attendance.objects.filter(
            user=request.user,
            status='Alfa'
        ).count(),

    }

    return render(
        request,
        'riwayat_absensi.html',
        context
    )


# ABSENSI SISWA

@login_required
def tambah_absensi(request):

    if request.user.is_superuser:
        return redirect('dashboard')

    hari_ini = date.today()

    sudah_absen = Attendance.objects.filter(
        user=request.user,
        tanggal=hari_ini
    ).exists()

    if sudah_absen:

        return render(
            request,
            'sudah_absen.html'
        )

    if request.method == 'POST':

        form = AttendanceForm(request.POST)

        if form.is_valid():

            absensi = form.save(commit=False)

            absensi.user = request.user

            absensi.save()

            return redirect('dashboard')

    else:

        form = AttendanceForm()

    return render(
        request,
        'absensi_form.html',
        {
            'form': form
        }
    )


# AJUKAN IZIN
@login_required
def ajukan_izin(request):

    Attendance.objects.create(
        user=request.user,
        status='Pending Izin'
    )

    return redirect('dashboard')


# APPROVE IZIN ADMIN
@login_required
def approve_izin(request, id):

    if not request.user.is_superuser:
        return redirect('dashboard')

    data = Attendance.objects.get(id=id)

    data.status = 'Izin'
    data.approved = True

    data.save()

    return redirect('monitoring_absensi')


# HAPUS ABSENSI
@login_required
def hapus_absensi(request, id):

    data = Attendance.objects.get(id=id)

    data.delete()

    return redirect('dashboard')


# EDIT PROFILE
@login_required
def edit_profile(request):

    if request.method == 'POST':

        form = EditProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            return redirect('dashboard')

    else:

        form = EditProfileForm(
            instance=request.user
        )

    return render(request,
                  'edit_profile.html',
                  {'form': form})


# MANAJEMEN SISWA
@login_required
def manajemen_siswa(request):

    if not request.user.is_superuser:
        return redirect('dashboard')

    users = User.objects.all()

    return render(request,
                  'manajemen_siswa.html',
                  {'users': users})


# HAPUS SISWA
@login_required
def hapus_siswa(request, id):

    if not request.user.is_superuser:
        return redirect('dashboard')

    user = get_object_or_404(User, id=id)

    user.delete()

    return redirect('manajemen_siswa')

#MONITORING ABSENSI
@login_required
def monitoring_absensi(request):

    if not request.user.is_superuser:
        return redirect('dashboard')

    data = Attendance.objects.all().order_by('-tanggal')

    return render(
        request,
        'monitoring_absensi.html',
        {'data': data}
    )


# EXPORT LAPORAN
@login_required
def export_laporan(request):

    if not request.user.is_superuser:
        return redirect('dashboard')

    response = HttpResponse(
        content_type='text/csv'
    )

    response['Content-Disposition'] = 'attachment; filename="laporan_absensi.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Username',
        'Tanggal',
        'Status'
    ])

    data = Attendance.objects.all()

    for d in data:

        writer.writerow([
            d.user.username,
            d.tanggal,
            d.status
        ])

    return response

def logout_user(request):
    logout(request)
    return redirect('login')