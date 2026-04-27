%define srcname wheel

Name:           python3-wheel
Version:        0.46.1
Release:        1%{?dist}
Summary:        Wheel built-package format for Python
Summary(ru):    Wheel — формат пакетов Python, совместимый с pip
License:        MIT
URL:            https://pypi.org/project/wheel
Source0:        https://pypi.org/packages/source/w/wheel/wheel-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
%if %{with bootstrap}
BuildRequires:  python3-setuptools
%endif

Requires:       python3
Provides:       python%{python3_version}dist(wheel) = %{version}-%{release}

%description
Wheel is the standard built-package format for Python. It enables reliable distribution
and installation of Python packages and is supported by pip and PyPI. This package
provides the tooling to build and handle wheel archives.

%description -l ru
Wheel — стандартный формат «собранных» пакетов для Python. Он обеспечивает удобное
распространение и установку Python-пакетов и поддерживается pip и PyPI. Пакет
предоставляет инструменты для сборки и работы с wheel-архивами.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%build
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
pip3 install \
    --ignore-installed \
    --no-deps \
    --root=%{buildroot} \
    --no-index \
    --no-user \
    --find-links=dist \
    wheel

%check
python3 setup.py test

%files
%defattr(-,root,root,-)
%{_bindir}/%{srcname}
%{python3_sitelib}/*

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 0.46.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
