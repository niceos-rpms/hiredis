Name:           hiredis
Version:        1.2.0
Release:        1%{?dist}
Summary:        C client library for the Redis database
Summary(ru):    Библиотека для работы с Redis на языке C
License:        BSD-3-Clause
URL:            https://github.com/redis/hiredis
Source0:        hiredis-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  make
BuildRequires:  redis

%description
Hiredis is a minimalistic C client library for Redis. It provides a simple and
efficient way to connect to a Redis server and execute commands. The library supports
asynchronous operation mode and is portable across platforms.

Its core features include connection management, issuing commands and parsing replies,
support for Redis data types, and robust error handling. Due to its small footprint
and high performance, hiredis is well suited for high-load applications that require
fast access to Redis.

%description -l ru
Hiredis — это минималистичная библиотека на языке C для взаимодействия с Redis. Она
предоставляет простой и эффективный способ подключения к серверу Redis и выполнения
команд. Библиотека поддерживает асинхронный режим работы и совместима с различными
платформами.

Основные функции Hiredis включают: создание и управление соединениями с сервером Redis,
выполнение запросов и получение ответов, поддержку различных типов данных Redis, а также
обработку ошибок. Благодаря минимальному потреблению ресурсов и высокой скорости
выполнения команд Hiredis подходит для высоконагруженных приложений, требующих быстрого
доступа к данным.

%package        devel
Summary:        Development files for the hiredis library
Summary(ru):    Файлы для разработки приложений с использованием библиотеки hiredis
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
Development files for hiredis, including header files, linker files, and pkg-config
metadata needed to build applications using the hiredis library.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит заголовочные файлы, библиотеки для линковки и файлы
pkg-config, необходимые для разработки приложений, использующих библиотеку hiredis.

%prep
%autosetup -p1

%build
%make_build PREFIX=%{_prefix}

%install
%make_install PREFIX=%{_prefix}

%if 0%{?with_check}
%check
make check %{?_smp_mflags}
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%{_libdir}/libhiredis.so.*

%files devel
%doc CHANGELOG.md README.md
%dir %{_includedir}/%{name}
%{_includedir}/%{name}/
%{_libdir}/libhiredis.a
%{_libdir}/libhiredis.so
%{_libdir}/pkgconfig/%{name}.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
