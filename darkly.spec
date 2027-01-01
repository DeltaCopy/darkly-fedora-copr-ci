# Credits: hazel-bunny (https://github.com/hazel-bunny)
%bcond kf5 %[%{undefined rhel} || 0%{?rhel} < 10]

Name:           darkly

%global style_id org.kde.%{name}
%global forgeurl https://github.com/Bali10050/Darkly
Version: 0.7.0
%forgemeta

%define qt5_version 5.15.2
%define kf5_version 5.102.0
%define qt6_version 6.7.0
%define kf6_version 6.10.0

Release:        2%{?dist}
Summary:        Fork of Lightly (A modern style for Qt applications)
License:        GPL-2.0-or-later
URL:            %{forgeurl}
Source:         %{forgesource}

BuildRequires:  gcc-c++
BuildRequires:  cmake >= 3.16
BuildRequires:  extra-cmake-modules >= %{kf5_version}
BuildRequires:  gettext

%if %{with kf5}
#qt5
BuildRequires:  cmake(Qt5DBus)                 >= %{qt5_version}
BuildRequires:  cmake(Qt5Quick)                >= %{qt5_version}
BuildRequires:  cmake(Qt5Widgets)              >= %{qt5_version}

#kf5
BuildRequires:  cmake(KF5Config)               >= %{kf5_version}
BuildRequires:  cmake(KF5ConfigWidgets)        >= %{kf5_version}
BuildRequires:  cmake(KF5CoreAddons)           >= %{kf5_version}
BuildRequires:  cmake(KF5FrameworkIntegration) >= %{kf5_version}
BuildRequires:  cmake(KF5GuiAddons)            >= %{kf5_version}
BuildRequires:  cmake(KF5I18n)                 >= %{kf5_version}
BuildRequires:  cmake(KF5IconThemes)           >= %{kf5_version}
BuildRequires:  cmake(KF5KCMUtils)             >= %{kf5_version}
BuildRequires:  cmake(KF5Kirigami2)            >= %{kf5_version}
BuildRequires:  cmake(KF5WindowSystem)         >= %{kf5_version}
BuildRequires:  kf5-rpm-macros

Requires:       (%{name}-qt5 if qt5-qtbase-gui)
%endif

#qt6
BuildRequires:  cmake(Qt6Core)                 >= %{qt6_version}
BuildRequires:  cmake(Qt6DBus)                 >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui)                  >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick)                >= %{qt6_version}
BuildRequires:  cmake(Qt6UiTools)              >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets)              >= %{qt6_version}

#kf6
BuildRequires:  cmake(KF6CoreAddons)           >= %{kf6_version}
BuildRequires:  cmake(KF6Config)               >= %{kf6_version}
BuildRequires:  cmake(KF6ConfigWidgets)        >= %{kf6_version}
BuildRequires:  cmake(KF6Crash)                >= %{kf6_version}
BuildRequires:  cmake(KF6FrameworkIntegration) >= %{kf6_version}
BuildRequires:  cmake(KF6GuiAddons)            >= %{kf6_version}
BuildRequires:  cmake(KF6GlobalAccel)          >= %{kf6_version}
BuildRequires:  cmake(KF6I18n)                 >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes)           >= %{kf6_version}
BuildRequires:  cmake(KF6KCMUtils)             >= %{kf6_version}
BuildRequires:  cmake(KF6KIO)                  >= %{kf6_version}
BuildRequires:  cmake(KF6Kirigami2)            >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications)        >= %{kf6_version}
BuildRequires:  cmake(KF6Package)              >= %{kf6_version}
BuildRequires:  cmake(KF6WindowSystem)         >= %{kf6_version}

BuildRequires:  cmake(KDecoration3)
BuildRequires:  cmake(KWayland)
BuildRequires:  cmake(Plasma)
BuildRequires:  cmake(Plasma5Support)

BuildRequires:  kf6-rpm-macros
BuildRequires:  kf6-filesystem
BuildRequires:  kf6-kpackage-devel
BuildRequires:  kwin-devel
BuildRequires:  libepoxy-devel
BuildRequires:  libdrm-devel
BuildRequires:  vulkan-headers
BuildRequires:  vulkan-loader-devel
BuildRequires:  wayland-devel

BuildRequires:  pkgconfig(x11-xcb)
BuildRequires:  pkgconfig(xcb)

Requires:       (%{name}-qt6 if qt6-qtbase)

Obsoletes:      %{name} <= %{version}

%description
Darkly is a fork of Lightly, which in turn is forked from the Breeze theme style
that aims to be visually modern and minimalistic. This style brings a fresh and
unique look to your applications

This package includes:
- QT Application Style
- QQC2 style
- Window Decoration
- Plasma Theme
- Color Scheme

%files -f %{name}_kwin_deco.lang -f %{name}_style_config.lang
%license COPYING
%doc AUTHORS README.md
%{_kf6_bindir}/%{name}-settings6
%{_kf6_qtplugindir}/kstyle_config/%{name}styleconfig.so
%{_kf6_qtplugindir}/org.kde.kdecoration3/%{style_id}.so
%{_kf6_qtplugindir}/org.kde.kdecoration3.kcm/kcm_%{name}decoration.so
%{_kf6_qtplugindir}/kwin/effects/plugins/floatingTitlebar.so
%{_kf6_datadir}/applications/kcm_%{name}decoration.desktop
%{_kf6_datadir}/applications/%{name}styleconfig.desktop
%{_kf6_datadir}/color-schemes/Darkly.colors
%{_kf6_datadir}/icons/hicolor/scalable/apps/%{name}-settings.svgz
%{_kf6_datadir}/kservices6/%{name}decorationconfig.desktop
%{_kf6_datadir}/kstyle/themes/%{name}.themerc
%{_kf6_datadir}/plasma/desktoptheme/%{name}
%{_qt6_qmldir}/org/kde/%{name}
%{_qt6_qmldir}/org/kde/kirigami/styles/%{style_id}
%{_kf6_plugindir}/kirigami/platform/%{style_id}.so*
%{_kf6_qtplugindir}/%{name}

#-------------------------------------------------------------------------------

%if %{with kf5}
%package        qt5
Summary:        Darkly widget style for Qt 5

%description    qt5
%{summary}.

%files qt5
%{_kf5_qtplugindir}/styles/%{name}5.so
%endif

#-------------------------------------------------------------------------------

%package        qt6
Summary:        Darkly widget style for Qt 6

%description    qt6
%{summary}.

%files qt6
%{_kf6_qtplugindir}/styles/%{name}6.so

#-------------------------------------------------------------------------------

%package        devel
Summary:        Development files for Darkly
Requires:       %{name}

%description    devel
%{summary}.

%files devel
%{_kf6_libdir}/cmake/Darkly/
%{_kf6_libdir}/cmake/QQC2DarklyStyle/

#-------------------------------------------------------------------------------

%prep
%forgeautosetup -p1

%build
mkdir qt6build qt5build
pushd qt6build
%cmake_kf6 -Wno-author -Wno-dev -S .. -DBUILD_QT6=ON -DBUILD_QT5=OFF
%cmake_build
popd

%if %{with kf5}
pushd qt5build
%cmake_kf5 -Wno-author -Wno-dev -S .. -DBUILD_QT6=OFF -DBUILD_QT5=ON
%cmake_build
popd
%endif

%install
pushd qt6build
%cmake_install
popd

%if %{with kf5}
pushd qt5build
%cmake_install
popd
%endif

%find_lang %{name}_kwin_deco --with-kde
%find_lang %{name}_style_config --with-kde

%changelog
%autochangelog
