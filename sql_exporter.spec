%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name:    sql_exporter
Version: 0.25.0
Release: 1%{?dist}
Summary: Prometheus exporter for SQL database metrics
License: MIT
URL:     https://github.com/burningalchemist/sql_exporter

Source0: https://github.com/burningalchemist/sql_exporter/releases/download/%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Database agnostic SQL exporter for Prometheus.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Dec 12 2026 Ivan Garcia <igarcia@cloudox.org> - 0.25.0-1
- Update to 0.25.0
- [CHANGE] linux/armv7 is no longer supported.
- [CHANGE] The lib/pq driver is removed from the default driver bundle; jackc/pgx/v5/stdlib is now the default PostgreSQL driver. The postgres:// and postgresql:// URL schemes work as before.
- [CHANGE] Snowflake, Vertica and OracleDB drivers are removed from the default driver bundle and released binaries; they are only in the "-extra" container image.
- [FEATURE] Add AWS IAM authentication. #1176
- Built with Go 1.26.11
- Dependency updates: MSSQL 1.12.0, MySQL 1.11.0, Vertica 1.4.0, prometheus/exporter-toolkit 0.21.0, k8s.io/client-go 0.37.3, dburl 0.43.0
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.24.14-1
- Update to 0.24.14
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Fix spec typos and normalize summary/changelog
- 0.24.14: Deprecation notice: from 0.25.0 linux/armv7 support, the lib/pq driver and
  fully-commercial drivers (Snowflake, Vertica, possibly OracleDB) leave the default bundle
- 0.24.14: Built with Go 1.26.11; CVE-2026-111497, CVE-2026-116591, CVE-2026-97054 addressed
- 0.24.14: Update Clickhouse 2.51.0, Snowflake 2.4.0, pgx 5.13.0 and other dependencies
- 0.24.13: fix: retry MySQL TLS config registration after a failure #1136
- 0.24.13: fix: build with -tags nomysql #1137
- 0.24.13: fix: resolve a secret reference given with -config.data-source-name #1138
- 0.24.13: docs: gcpsecretmanager syntax, Vault engine_version, PgBouncer page,
  value_label key, io_stall example, k8s-secret link, cmdline flags #1139-#1145
- 0.24.13: Built with Go 1.26.10; CVE-2026-116587, CVE-2026-116585, CVE-2026-116586,
  CVE-2026-78661, CVE-2026-97045 addressed
- 0.24.13: Update Vertica 1.3.9, Clickhouse 2.50.0 and other dependencies
- 0.24.12: Security release; built with Go 1.26.10; CVE-2026-111943 addressed
- 0.24.12: fix: skip the first ping when enable_ping is false #1126
- 0.24.12: fix: distinguish query metrics by collector #1127
- 0.24.12: fix: apply the global settings on reload #1128
- 0.24.12: fix: give each warmup step its own scrape_timeout #1129
- 0.24.12: fix: warm up collectors when scrape_timeout is zero #1130
- 0.24.12: fix: honor no_prepared_statement on query_ref metrics #1131
- 0.24.12: fix: reject static labels that repeat key or value labels #1132
- 0.24.11: fix: trim the leading comma from the log context #1115
- 0.24.11: fix: keep jobs[] filters per request in the metrics handler #1116
- 0.24.11: fix: accept overlapping collector references #1117
- 0.24.11: fix: accept non-string values in JSON secrets #1118
- 0.24.11: fix: report a scrape mode change on reload #1119
- 0.24.11: fix: keep the config when a reload fails #1120
- 0.24.11: fix: do not cache a failed query under min_interval #1121
- 0.24.11: Built with Go 1.26.9
- 0.24.10: fix: skip broken unreferenced collector files during config load #1106
- 0.24.10: Built with Go 1.26.9; CVE-2026-78669, CVE-2026-78667, CVE-2026-97031,
  CVE-2026-56866, CVE-2026-94439, CVE-2026-94448, CVE-2026-97032, CVE-2026-78663,
  CVE-2026-56857, CVE-2026-78659, CVE-2026-78660, CVE-2026-94440, CVE-2026-97030 addressed
- 0.24.10: Update Snowflake 2.3.0, Clickhouse 2.49.0, client_golang 1.25.0 and others
- 0.24.9: Built with Go 1.26.8; CVE-2026-84445, CVE-2026-56855, CVE-2026-78662 addressed
- 0.24.9: Update MSSQL 1.11.2, MySQL 1.10.1, go-ora, Snowflake 2.2.0, pgx 5.11.0,
  exporter-toolkit 0.20.0 and other dependencies
* Sat Sep 05 2026 Ivan Garcia <igarcia@cloudox.org> - 0.24.8-1
- CVE addressed: CVE-2026-84304
* Wed Jun 10 2026 Ivan Garcia <igarcia@cloudox.org> - 0.24.4-1
- Security: Add a new workflow to enable automated vulnerability checking for Go code using govulncheck
- Security: Add a new workflow to enable automated vulnerability checking for released binaries (linux/amd64) using govulncheck
* Wed Jun 10 2026 Ivan Garcia <igarcia@cloudox.org> - 0.24.1-1
- Initial packaging for the 0.24.1 branch
