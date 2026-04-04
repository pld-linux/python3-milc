#
# Conditional build:
%bcond_with	tests	# unit tests

%define		module	milc
Summary:	Opinionated Batteries-Included Python 3 CLI Framework
Name:		python3-%{module}
Version:	1.10.0
Release:	1
License:	MIT
Group:		Libraries/Python
Source0:	https://files.pythonhosted.org/packages/source/m/milc/%{module}-%{version}.tar.gz
# Source0-md5:	1c80b25b22dd52cf341b45586551cc89
URL:		https://pypi.org/project/milc/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.2
%if %{with tests}
#BuildRequires:	python3-
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
# when using /usr/bin/env or other in-place substitutions
#BuildRequires:	sed >= 4.0
%if %{with doc}
BuildRequires:	sphinx-pdg-3
%endif
Requires:	python3-modules >= 1:3.2
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Opinionated Batteries-Included Python 3 CLI Framework.

%prep
%setup -q -n %{module}-%{version}

# fix #!/usr/bin/env python -> #!/usr/bin/python:
%{__sed} -i -e '1s,^#!.*python3,#!%{__python3},' milc-color

%build
%py3_build_pyproject

%if %{with tests}
%{__python3} -m zipfile -e build-3/*.whl build-3-test
# use explicit plugins list for reliable builds (delete PYTEST_PLUGINS if empty)
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTEST_PLUGINS= \
%{__python3} -m pytest -o pythonpath="$PWD/build-3-test" tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%{_bindir}/milc-color
%dir %{py3_sitescriptdir}/%{module}
%{py3_sitescriptdir}/%{module}/py.typed
%{py3_sitescriptdir}/%{module}/*.py
%{py3_sitescriptdir}/%{module}/__pycache__
%dir %{py3_sitescriptdir}/%{module}/subcommand
%{py3_sitescriptdir}/%{module}/subcommand/*.py
%{py3_sitescriptdir}/%{module}/subcommand/__pycache__
%{py3_sitescriptdir}/%{module}-%{version}.dist-info
