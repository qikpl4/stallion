%global source_date_epoch_from_changelog 0
# Xfce 4.21 spec file - Maintainable for 4.22
%global xfce_major 4
%global xfce_minor 21
%global xfce_version %{xfce_major}.%{xfce_minor}

Name:           libxfce4windowing
Version:        4.21.0
Release:        1%{?dist}
Summary:        Windowing concept abstraction library for X11 and Wayland

License:        LGPL-2.1-or-later
URL:            https://docs.xfce.org/xfce/libxfce4windowing/start
Source0:        https://archive.xfce.org/src/xfce/%{name}/%{xfce_version}/%{name}-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  meson >= 0.57.0
BuildRequires:  python3
BuildRequires:  xfce4-dev-tools
BuildRequires:  gtk-doc
BuildRequires:  vala
BuildRequires:  pkgconfig(gdk-3.0) >= 3.24.41
BuildRequires:  pkgconfig(gdk-pixbuf-2.0) >= 2.42.10
BuildRequires:  pkgconfig(gdk-wayland-3.0) >= 3.24.41
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.80.0
BuildRequires:  pkgconfig(glib-2.0) >= 2.80.0
BuildRequires:  pkgconfig(gobject-2.0) >= 2.80.0
BuildRequires:  pkgconfig(gobject-introspection-1.0) >= 1.80.1
BuildRequires:  pkgconfig(gtk+-3.0) >= 3.24.41
BuildRequires:  pkgconfig(wayland-client) >= 1.22
BuildRequires:  pkgconfig(wayland-protocols) >= 1.45
BuildRequires:  pkgconfig(wayland-scanner) >= 1.22
BuildRequires:  pkgconfig(wlr-protocols)
BuildRequires:  pkgconfig(gdk-x11-3.0) >= 3.24.41
BuildRequires:  pkgconfig(libdisplay-info) >= 0.1.1
BuildRequires:  pkgconfig(libwnck-3.0) >= 43.0
BuildRequires:  pkgconfig(x11) >= 1.8.7
BuildRequires:  pkgconfig(xrandr) >= 1.5.2
BuildRequires:  pkgconfig(xext) >= 1.3.4

# Pull in gdk-pixbuf2-modules-extra for loaders for icons
# https://bugzilla.redhat.com/show_bug.cgi?id=2359089
Recommends:     gdk-pixbuf2-modules-extra

%description
Libxfce4windowing is an abstraction library that attempts to present
windowing concepts (screens, toplevel windows, workspaces, etc.) in a
windowing-system-independent manner.

Currently, X11 is fully supported, via libwnck.  Wayland is partially
supported, through various Wayland protocol extensions.  However, the
full range of operations available on X11 is not available on Wayland,
due to missing features in these protocol extensions.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%autosetup

%build
%meson \
    -Dgtk-doc=true \
    -Dintrospection=true \
    -Dvala=enabled \
    -Dx11=enabled \
    -Dwayland=enabled

%meson_build

%install
%meson_install

%find_lang %{name}

%check
%meson_test

%files -f %{name}.lang
%license COPYING
%doc NEWS
%{_libdir}/libxfce4windowing-0.so.*
%{_libdir}/libxfce4windowingui-0.so.*
%{_libdir}/girepository-1.0/Libxfce4windowing-0.0.typelib
%{_libdir}/girepository-1.0/Libxfce4windowingui-0.0.typelib

%files devel
%dir %{_includedir}/xfce4
%{_includedir}/xfce4/libxfce4windowing-0/
%{_libdir}/libxfce4windowing-0.so
%{_libdir}/libxfce4windowingui-0.so
%{_libdir}/pkgconfig/libxfce4windowing-0.pc
%{_libdir}/pkgconfig/libxfce4windowing-x11-0.pc
%{_libdir}/pkgconfig/libxfce4windowingui-0.pc
%{_datadir}/gir-1.0/Libxfce4windowing-0.0.gir
%{_datadir}/gir-1.0/Libxfce4windowingui-0.0.gir
%{_datadir}/vala/vapi/libxfce4windowing-0*
%{_datadir}/vala/vapi/libxfce4windowingui-0*
%doc %{_datadir}/gtk-doc/html/libxfce4windowing-0
%doc %{_datadir}/gtk-doc/html/libxfce4windowingui-0

%changelog
