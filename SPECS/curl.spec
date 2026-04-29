%bcond_with 32bit

Name:           curl
Version:        8.18.0
Release:        2%{?dist}
Summary:        Command line tool and library for transferring data with URLs
Summary(ru):    Инструмент командной строки и библиотека для передачи данных по URL
License:        MIT
URL:            https://curl.se
Source0:        https://curl.se/download/%{name}-%{version}.tar.xz

Patch1001: 	curl-8.18.0-CVE-2026-3805-smb-uaf.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  ca-certificates
BuildRequires:  libssh2-devel
BuildRequires:  openssl-devel
%if %{with bootstrap}
BuildRequires:  krb5-devel
%endif

%if 0%{?with_check}
BuildRequires:  python3
%endif

Requires:       ca-certificates
Requires:       libssh2
Requires:       openssl-libs
Requires:       %{name}-libs = %{version}-%{release}

%description
curl is a command line tool and library for transferring data with URLs. It supports a
wide range of protocols including HTTP(S) and FTP, and is widely used for automation,
testing, and integration with web services and APIs.

%description -l ru
curl — инструмент командной строки и библиотека для передачи данных по URL. Он
поддерживает множество протоколов, включая HTTP(S) и FTP, и широко применяется для
автоматизации, тестирования и интеграции с веб-сервисами и API.

%package devel
Summary:        Development files for applications which use curl
Summary(ru):    Файлы для разработки приложений, использующих curl
Requires:       %{name} = %{version}-%{release}
Provides:       libcurl-devel = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files, pkg-config metadata, and development
libraries required to build applications that use libcurl.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы, метаданные pkg-config и библиотеки
разработки, необходимые для сборки приложений, использующих libcurl.

%package libs
Summary:        Libraries for transferring data with URL syntax
Summary(ru):    Библиотеки для передачи данных с использованием URL-синтаксиса
Requires:       ca-certificates
Requires:       libssh2
Provides:       libcurl = %{version}-%{release}

%description -n %{name}-libs
This package contains the libcurl runtime libraries required by applications that use
curl's URL transfer functionality.

%description -l ru -n %{name}-libs
Пакет содержит библиотеки времени выполнения libcurl, необходимые приложениям,
использующим возможности curl по передаче данных по URL.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 \
    CFLAGS="%{optflags}" \
    CXXFLAGS="%{optflags}" \
    --disable-static \
    --enable-threaded-resolver \
    --enable-hidden-symbols \
    --with-openssl \
    --with-gssapi \
    --with-libssh2 \
    --with-ca-bundle=%{_sysconfdir}/pki/tls/certs/ca-bundle.crt
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
CC="gcc -m32" CXX="g++ -m32"          \
PKG_CONFIG_PATH=/usr/lib32/pkgconfig  \
../configure --prefix=/usr            \
            --libdir=/usr/lib32       \
            --host=i686-pc-linux-gnu  \
            --disable-static          \
            --with-openssl            \
            --enable-ares             \
            --with-ca-path=/etc/ssl/certs
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

install -v -d -m 0755 %{buildroot}%{_docdir}/%{name}-%{version}
%{_fixperms} %{buildroot}/*

%check
%make_build check

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_bindir}/*
%{_mandir}/man1/*

%files -n %{name}-devel
%defattr(-,root,root)
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*
%{_datadir}/aclocal/libcurl.m4
%{_mandir}/man3/*
%{_docdir}/%{name}-%{version}

%files -n %{name}-libs
%defattr(0755,root,root)
%{_libdir}/libcurl.so.*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Apr 29 2026 Stanislav Belikov <niceos@ncsgp.ru> - 8.18.0-2
- Backport upstream SMB connection reuse fix for CVE-2026-3805.
- Keep curl/libcurl on the NiceOS 5.2 stable 8.18.x line to avoid unnecessary behavior changes.
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 8.18.0-1
- Update to 8.18.0
* Sun Nov 30 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 8.17.0-1
- Обновление curl
* Tue Apr 01 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 8.14.1-1
- Первая сборка для curl
