Name:           perl-DynaLoader-Functions
Version:        0.004
Release:        1%{?dist}
Summary:        Deconstructed dynamic C library loading
Summary(ru):    Декомпозированная загрузка динамических C-библиотек

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/DynaLoader-Functions
Source0:        https://cpan.metacpan.org/authors/id/Z/ZE/ZEFRAM/DynaLoader-Functions-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Апстрим использует лицензию perl_5 (GPL-1.0-or-later OR Artistic-1.0-Perl).
# EN: Upstream uses perl_5 licensing (GPL-1.0-or-later OR Artistic-1.0-Perl).

# RU: Исключаем ложные Requires от генераторов.
# EN: Exclude spurious auto-generated Requires.
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}perl\\(VMS::Filespec\\)

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(Test::More)

Requires:       perl(Carp)
Requires:       perl(DynaLoader)

%description
This module provides a function-based interface to dynamic loading as used by
Perl. Some details of dynamic loading are very platform-dependent, so correct
use of these functions requires the programmer to be mindful of platform
variations.

%description -l ru
Этот модуль предоставляет функциональный интерфейс к механизму динамической
загрузки, используемому Perl. Поскольку детали динамической загрузки существенно
зависят от платформы, корректное использование функций требует учитывать
возможные различия между платформами.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       coreutils
Requires:       perl(ExtUtils::CBuilder)
Requires:       perl(File::Spec)
Requires:       perl(Test::Harness)

%description -n %{name}-tests
Tests from %{name}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Набор тестов из %{name}. Запуск: "%{_libexecdir}/%{name}/test".

%prep
%autosetup -n DynaLoader-Functions-%{version}

# RU: Помогаем генераторам распознать Perl-скрипты тестов.
# EN: Help generators recognize Perl test scripts.
for F in t/*.t; do
    perl -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!\s*perl}{$Config{startperl}}' "$F"
    chmod 0755 "$F"
done

%build
%{__perl} Build.PL --installdirs=vendor --optimize="%{optflags}"
./Build

%install
./Build install --destdir=%{buildroot} --create_packlist=0

# RU: Обязательная чистка служебного мусора Perl (правило NiceOS).
# EN: Mandatory cleanup of Perl packaging litter (NiceOS rule).
find %{buildroot} -type f -name perllocal.pod -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

# RU: Устанавливаем тесты отдельным раннером (нужен writable CWD).
# EN: Install tests with a runner (needs a writable CWD).
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/
rm -rf %{buildroot}%{_libexecdir}/%{name}/t/pod*

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/bash
set -euo pipefail
DIR="$(mktemp -d)"
trap 'rm -rf "$DIR"' EXIT

cp -a %{_libexecdir}/%{name}/* "$DIR"/
pushd "$DIR" >/dev/null
prove -I . -j "$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)"
popd >/dev/null
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

%{_fixperms} -c %{buildroot}

%check
./Build test

%files -f %{name}.files
%doc Changes README

%files -n %{name}-tests
%{_libexecdir}/%{name}

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.004-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
