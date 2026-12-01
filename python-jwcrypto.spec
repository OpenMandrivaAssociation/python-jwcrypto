Name:		python-jwcrypto
Version:	1.5.8
Release:	1
Summary:	Implementation of JOSE Web standards
License:	LGPL-3.0-or-later
Group:		Development/Python
URL:		https://github.com/latchset/jwcrypto
Source0:	jwcrypto-1.5.8.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(hatchling)

%description
Implementation of JOSE Web standards.

%prep
%setup -q -n jwcrypto-1.5.8

%install -a
rm -rf %{buildroot}%{_docdir}/jwcrypto

%files
%license LICENSE
%doc README.md
%{python_sitelib}/jwcrypto
%{python_sitelib}/jwcrypto-1.5.8.dist-info
