from django.contrib import admin
from django.urls import path

from django.contrib.auth import views as auth_views

from absensi import views


urlpatterns = [

    path('admin/', admin.site.urls),

    # ==========================
    # DASHBOARD
    # ==========================
    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    # ==========================
    # REGISTER
    # ==========================
    path(
        'register/',
        views.register,
        name='register'
    ),

    # ==========================
    # LOGIN
    # ==========================
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    # ==========================
    # LOGOUT
    # ==========================
    path(
        'logout/',
        views.logout_user,
        name='logout'
    ),

    # ==========================
    # ABSENSI
    # ==========================
    path(
        'tambah-absensi/',
        views.tambah_absensi,
        name='tambah_absensi'
    ),

    path(
        'ajukan-izin/',
        views.ajukan_izin,
        name='ajukan_izin'
    ),

    path(
    'riwayat-absensi/',
    views.riwayat_absensi,
    name='riwayat_absensi'
    ),

    path(
        'hapus-absensi/<int:id>/',
        views.hapus_absensi,
        name='hapus_absensi'
    ),

    # ==========================
    # PROFILE
    # ==========================
    path(
        'edit-profile/',
        views.edit_profile,
        name='edit_profile'
    ),

    # ==========================
    # MANAJEMEN SISWA
    # ==========================
    path(
        'manajemen-siswa/',
        views.manajemen_siswa,
        name='manajemen_siswa'
    ),

    path(
        'hapus-siswa/<int:id>/',
        views.hapus_siswa,
        name='hapus_siswa'
    ),

    # ==========================
    # MONITORING ABSENSI
    # ==========================
    path(
        'monitoring-absensi/',
        views.monitoring_absensi,
        name='monitoring_absensi'
    ),

    path(
        'approve-izin/<int:id>/',
        views.approve_izin,
        name='approve_izin'
    ),

]