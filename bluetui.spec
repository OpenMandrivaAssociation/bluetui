%global debug_package %{nil}

Name:		bluetui
Version:	0.8.1
Release:	1
Source0:	https://github.com/pythops/bluetui/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:	%{name}-%{version}-vendor.tar.gz
Summary:	TUI for managing bluetooth on Linux
URL:		https://github.com/pythops/bluetui
License:	GPL-3.0
Group:		Network/Bluetooth

BuildRequires:	cargo
BuildRequires:	pkgconfig(dbus-1)
BuildRequires:	rust-packaging
BuildRequires:  rust-srpm-macros
%description
%summary

%prep
%autosetup -p1
tar -zxf %{SOURCE1}
mkdir -p .cargo
cat >> .cargo/config.toml << EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"

EOF

%build
cargo build --release --offline --frozen

%install
install -dm0755 %{buildroot}%{_bindir}
install -Dm0755 target/release/%{name} %{buildroot}%{_bindir}/
# install -Dm0664 %{name}.desktop -t %{buildroot}%{_datadir}/applications

%check
cargo test --frozen

%files
%doc Readme.md
%license LICENSE
%{_bindir}/%{name}
# %{_datadir}/applications/%{name}.desktop
