# [1.27.0](https://github.com/bordumb/dataing/compare/v1.26.0...v1.27.0) (2026-11-29)


### Features

* **core:** add reviewed investigation knowledge ([#251](https://github.com/bordumb/dataing/issues/251)) ([0a8be01](https://github.com/bordumb/dataing/commit/0a8be01012bf7191297ef8ec50529c803fbc57ab))

# [1.26.0](https://github.com/bordumb/dataing/compare/v1.25.5...v1.26.0) (2026-09-29)


### Features

* **core:** every investigation starts in an issue (spec 0001 M5) ([#233](https://github.com/bordumb/dataing/issues/233)) ([0002152](https://github.com/bordumb/dataing/commit/00021522ad705bb1e609214bc7a2b03d0ff337b7)), closes [#211](https://github.com/bordumb/dataing/issues/211) [#221](https://github.com/bordumb/dataing/issues/221) [#N](https://github.com/bordumb/dataing/issues/N) [#N](https://github.com/bordumb/dataing/issues/N) [#42](https://github.com/bordumb/dataing/issues/42)

## [1.25.5](https://github.com/bordumb/dataing/compare/v1.25.4...v1.25.5) (2026-09-29)


### Bug Fixes

* **frontend:** keep the API client's shapes under orval 8 and regenerate it ([#232](https://github.com/bordumb/dataing/issues/232)) ([5831074](https://github.com/bordumb/dataing/commit/5831074496934a7ebc13262facdd4ab244123779)), closes [#221](https://github.com/bordumb/dataing/issues/221) [#230](https://github.com/bordumb/dataing/issues/230)

## [1.25.4](https://github.com/bordumb/dataing/compare/v1.25.3...v1.25.4) (2026-09-28)


### Bug Fixes

* **api:** refuse to run without a strong JWT secret ([#230](https://github.com/bordumb/dataing/issues/230)) ([58e44b0](https://github.com/bordumb/dataing/commit/58e44b0e76579077753933d51f5b2583b7f6580b))

## [1.25.3](https://github.com/bordumb/dataing/compare/v1.25.2...v1.25.3) (2026-09-28)


### Bug Fixes

* **core:** bump trino to 0.340 ([#228](https://github.com/bordumb/dataing/issues/228)) ([c76d83b](https://github.com/bordumb/dataing/commit/c76d83b2ae794061945e902c2158720de5f2d215)), closes [#224](https://github.com/bordumb/dataing/issues/224)

## [1.25.2](https://github.com/bordumb/dataing/compare/v1.25.1...v1.25.2) (2026-09-28)


### Bug Fixes

* **deps:** declare redis, keep greenlet, and move to SQLAlchemy 2.1 ([#220](https://github.com/bordumb/dataing/issues/220)) ([d607d42](https://github.com/bordumb/dataing/commit/d607d42842b2b6cea27510e7044f97941dc47882)), closes [#212](https://github.com/bordumb/dataing/issues/212) [#219](https://github.com/bordumb/dataing/issues/219) [#219](https://github.com/bordumb/dataing/issues/219) [#212](https://github.com/bordumb/dataing/issues/212)

## [1.25.1](https://github.com/bordumb/dataing/compare/v1.25.0...v1.25.1) (2026-09-28)


### Bug Fixes

* **core:** run the issue chat agent on Claude Opus 5.5 ([#211](https://github.com/bordumb/dataing/issues/211)) ([1a31082](https://github.com/bordumb/dataing/commit/1a31082c7f5b72040b55cb4df8f1e48e7c7a1d9c))

# [1.25.0](https://github.com/bordumb/dataing/compare/v1.24.10...v1.25.0) (2026-09-28)


### Features

* **api:** issue hub with shared agent chat, investigation briefs and steering ([#209](https://github.com/bordumb/dataing/issues/209)) ([b7c26b3](https://github.com/bordumb/dataing/commit/b7c26b3aea295cdfc11a8b87801dc34e73b2746f)), closes [#n](https://github.com/bordumb/dataing/issues/n) [#sn](https://github.com/bordumb/dataing/issues/sn)

## [1.24.10](https://github.com/bordumb/dataing/compare/v1.24.9...v1.24.10) (2026-09-28)


### Bug Fixes

* **core:** stop Redshift password injection from redirecting connections ([#207](https://github.com/bordumb/dataing/issues/207)) ([193b24f](https://github.com/bordumb/dataing/commit/193b24f9aff5600f4b4fa53f5d1cacc188f3f0b8))

## [1.24.9](https://github.com/bordumb/dataing/compare/v1.24.8...v1.24.9) (2026-09-28)


### Bug Fixes

* **core:** reject per-user credentials for datasources with no login ([#205](https://github.com/bordumb/dataing/issues/205)) ([3f9c9e4](https://github.com/bordumb/dataing/commit/3f9c9e4af6ab28f87f24574d476e0a3b04fc8522))

## [1.24.8](https://github.com/bordumb/dataing/compare/v1.24.7...v1.24.8) (2026-09-27)


### Bug Fixes

* **core:** normalize datasource login key to username ([#179](https://github.com/bordumb/dataing/issues/179)) ([2895134](https://github.com/bordumb/dataing/commit/28951340bf4359388f2f1c3d81e433c96eaa98d9)), closes [#171](https://github.com/bordumb/dataing/issues/171)

## [1.24.7](https://github.com/bordumb/dataing/compare/v1.24.6...v1.24.7) (2026-09-27)


### Bug Fixes

* **infra:** apply each database migration exactly once ([#181](https://github.com/bordumb/dataing/issues/181)) ([0346199](https://github.com/bordumb/dataing/commit/03461993e8870a5806f3c8b8d46122ede87cd105))

## [1.24.6](https://github.com/bordumb/dataing/compare/v1.24.5...v1.24.6) (2026-09-27)


### Bug Fixes

* **core:** stop migration 008 re-creating the teams table ([#170](https://github.com/bordumb/dataing/issues/170)) ([5f77b3e](https://github.com/bordumb/dataing/commit/5f77b3ecfafb1adbdda3e728cddc6fc52cdb7cac))

## [1.24.5](https://github.com/bordumb/dataing/compare/v1.24.4...v1.24.5) (2026-09-27)


### Bug Fixes

* **api:** enforce tenant isolation for investigations and worker datasources ([#149](https://github.com/bordumb/dataing/issues/149)) ([c0b457e](https://github.com/bordumb/dataing/commit/c0b457ec7373c4a23f3d50a30d8d586fd3ce54a8)), closes [#178](https://github.com/bordumb/dataing/issues/178)

## [1.24.4](https://github.com/bordumb/dataing/compare/v1.24.3...v1.24.4) (2026-09-27)


### Bug Fixes

* **api:** finish moving investigation queries to the unified schema ([#191](https://github.com/bordumb/dataing/issues/191)) ([fcffde5](https://github.com/bordumb/dataing/commit/fcffde5d2d3fce07d1f960e4ca81b3a759f3f07f))

## [1.24.3](https://github.com/bordumb/dataing/compare/v1.24.2...v1.24.3) (2026-09-27)


### Bug Fixes

* **core:** keep webhook URLs out of httpx request logs ([#161](https://github.com/bordumb/dataing/issues/161)) ([15ca355](https://github.com/bordumb/dataing/commit/15ca355c159a6e3f7a14f1cf3ab52a125cde0597)), closes [#153](https://github.com/bordumb/dataing/issues/153)

## [1.24.2](https://github.com/bordumb/dataing/compare/v1.24.1...v1.24.2) (2026-09-27)


### Bug Fixes

* **temporal:** validate investigation SQL in the executing datasource's dialect ([#178](https://github.com/bordumb/dataing/issues/178)) ([e473e5a](https://github.com/bordumb/dataing/commit/e473e5aecbf14a6396fce23bc0d62719411feb10)), closes [#163](https://github.com/bordumb/dataing/issues/163) [#163](https://github.com/bordumb/dataing/issues/163)

## [1.24.1](https://github.com/bordumb/dataing/compare/v1.24.0...v1.24.1) (2026-09-27)


### Bug Fixes

* **api:** stop writing pre-013 investigation columns and remove approvals ([#183](https://github.com/bordumb/dataing/issues/183)) ([bf18334](https://github.com/bordumb/dataing/commit/bf18334c2bb71322c10b5abaeafa9b02be5053ac)), closes [#162](https://github.com/bordumb/dataing/issues/162) [#150](https://github.com/bordumb/dataing/issues/150)

# [1.24.0](https://github.com/bordumb/dataing/compare/v1.23.6...v1.24.0) (2026-09-27)


### Features

* **ee:** support provider secrets, Slack URL checks, forms and slash commands ([#185](https://github.com/bordumb/dataing/issues/185)) ([a2261fa](https://github.com/bordumb/dataing/commit/a2261faf64a087122ddcbfbfc3d6e4ca0a3811ae))

## [1.23.6](https://github.com/bordumb/dataing/compare/v1.23.5...v1.23.6) (2026-09-27)


### Bug Fixes

* **frontend:** show API validation errors as text, not [object Object] ([#192](https://github.com/bordumb/dataing/issues/192)) ([3f48dcf](https://github.com/bordumb/dataing/commit/3f48dcfb641750dded40db322bfeb97bea6605ab))

## [1.23.5](https://github.com/bordumb/dataing/compare/v1.23.4...v1.23.5) (2026-09-27)


### Bug Fixes

* **core:** confine DuckDB-backed sources to their own location ([#176](https://github.com/bordumb/dataing/issues/176)) ([a119ad1](https://github.com/bordumb/dataing/commit/a119ad1df5543d8c78ec4ab9fbddd85bb07723d5))

## [1.23.4](https://github.com/bordumb/dataing/compare/v1.23.3...v1.23.4) (2026-09-27)


### Bug Fixes

* **api:** make the OpenAPI export deterministic ([#156](https://github.com/bordumb/dataing/issues/156)) ([ec8b97f](https://github.com/bordumb/dataing/commit/ec8b97f83553888af72071e702bde28b191554a9))

## [1.23.3](https://github.com/bordumb/dataing/compare/v1.23.2...v1.23.3) (2026-09-27)


### Bug Fixes

* **ee:** stop repeated runbook feedback from inflating usefulness_score ([#177](https://github.com/bordumb/dataing/issues/177)) ([c806f42](https://github.com/bordumb/dataing/commit/c806f42e58b25a1b3411518c1ad82264240b2d4b))

## [1.23.2](https://github.com/bordumb/dataing/compare/v1.23.1...v1.23.2) (2026-09-27)


### Bug Fixes

* **datasets:** list dataset investigations from the alert JSONB ([#160](https://github.com/bordumb/dataing/issues/160)) ([22a1c2f](https://github.com/bordumb/dataing/commit/22a1c2fa52aee2bdba3055cbc1dd6d25e75d9741))

## [1.23.1](https://github.com/bordumb/dataing/compare/v1.23.0...v1.23.1) (2026-09-27)


### Bug Fixes

* **core:** render stdlib logs through structlog's processors ([#154](https://github.com/bordumb/dataing/issues/154)) ([c916e3c](https://github.com/bordumb/dataing/commit/c916e3c1727e4b5392b03b7dd2e5ec2ea790c685))

# [1.23.0](https://github.com/bordumb/dataing/compare/v1.22.7...v1.23.0) (2026-09-27)


### Features

* type config field options and show_if, register EE adapters ([#165](https://github.com/bordumb/dataing/issues/165)) ([8929afe](https://github.com/bordumb/dataing/commit/8929afe89921f6f8517ea5c6567d89ab889290e1))

## [1.22.7](https://github.com/bordumb/dataing/compare/v1.22.6...v1.22.7) (2026-09-27)


### Bug Fixes

* **api:** read lineage providers from org settings, not query params ([#190](https://github.com/bordumb/dataing/issues/190)) ([eed6fd8](https://github.com/bordumb/dataing/commit/eed6fd89c08d032eebe885867630e609f4913e7b))

## [1.22.6](https://github.com/bordumb/dataing/compare/v1.22.5...v1.22.6) (2026-09-27)


### Bug Fixes

* **core:** bind get_schema filter values instead of splicing them into SQL ([#187](https://github.com/bordumb/dataing/issues/187)) ([c13250f](https://github.com/bordumb/dataing/commit/c13250fcede40a5aad16e85a9a3e956f67ca6638))

## [1.22.5](https://github.com/bordumb/dataing/compare/v1.22.4...v1.22.5) (2026-09-27)


### Bug Fixes

* **temporal:** stop hiding failed queries and evaluations from synthesis ([#182](https://github.com/bordumb/dataing/issues/182)) ([8e2db95](https://github.com/bordumb/dataing/commit/8e2db9517e1acab5655d916d3ae68f2e9fa57e0f))

## [1.22.4](https://github.com/bordumb/dataing/compare/v1.22.3...v1.22.4) (2026-09-27)


### Bug Fixes

* **git:** encrypt repository access tokens at rest ([#151](https://github.com/bordumb/dataing/issues/151)) ([293109d](https://github.com/bordumb/dataing/commit/293109d8b23fc6a398c97f0ca664dba1303d157e))

## [1.22.3](https://github.com/bordumb/dataing/compare/v1.22.2...v1.22.3) (2026-09-27)


### Bug Fixes

* **ee:** read integration webhook headers case-insensitively ([#173](https://github.com/bordumb/dataing/issues/173)) ([922bf95](https://github.com/bordumb/dataing/commit/922bf956053c983c5b6a578ae472a7ac4f425065))

## [1.22.2](https://github.com/bordumb/dataing/compare/v1.22.1...v1.22.2) (2026-09-27)


### Bug Fixes

* **safety:** reject COPY and other write-capable SQL statements ([#163](https://github.com/bordumb/dataing/issues/163)) ([3f4784c](https://github.com/bordumb/dataing/commit/3f4784c5ee91e2dfcdb0ec931eddc03e4c9b2c98))

## [1.22.1](https://github.com/bordumb/dataing/compare/v1.22.0...v1.22.1) (2026-09-27)


### Bug Fixes

* **api:** confine tenant-supplied local paths to an operator root ([#168](https://github.com/bordumb/dataing/issues/168)) ([1809015](https://github.com/bordumb/dataing/commit/180901593e17a0f43d1d2c94f7dbb26886bc54b1)), closes [#164](https://github.com/bordumb/dataing/issues/164) [#148](https://github.com/bordumb/dataing/issues/148)

# [1.22.0](https://github.com/bordumb/dataing/compare/v1.21.10...v1.22.0) (2026-09-27)


### Features

* **api:** enforce org roles on every mutating route and in the UI ([#150](https://github.com/bordumb/dataing/issues/150)) ([6c10bb9](https://github.com/bordumb/dataing/commit/6c10bb98c010b72341d720c6875360082b91c868))

## [1.21.10](https://github.com/bordumb/dataing/compare/v1.21.9...v1.21.10) (2026-09-27)


### Bug Fixes

* **core:** send Postgres credentials verbatim, never from server PG* env ([#171](https://github.com/bordumb/dataing/issues/171)) ([5092f2e](https://github.com/bordumb/dataing/commit/5092f2eeaf5412708e8caed8c746f8c241e967a8))

## [1.21.9](https://github.com/bordumb/dataing/compare/v1.21.8...v1.21.9) (2026-09-27)


### Bug Fixes

* **core:** stop registering incomplete Cassandra and DynamoDB adapters ([#169](https://github.com/bordumb/dataing/issues/169)) ([71da977](https://github.com/bordumb/dataing/commit/71da9774207eed773482989b74e31e7f7ab4885f))

## [1.21.8](https://github.com/bordumb/dataing/compare/v1.21.7...v1.21.8) (2026-09-27)


### Bug Fixes

* **core:** make Redshift instantiable by deleting a dead adapter contract ([#175](https://github.com/bordumb/dataing/issues/175)) ([8b5cc5e](https://github.com/bordumb/dataing/commit/8b5cc5e16439d1cd04a2e35d7ba083e3009d5953))

## [1.21.7](https://github.com/bordumb/dataing/compare/v1.21.6...v1.21.7) (2026-09-27)


### Bug Fixes

* **api:** use dataset_ids consistently for investigation alerts ([#159](https://github.com/bordumb/dataing/issues/159)) ([a0aa32d](https://github.com/bordumb/dataing/commit/a0aa32d81db16ac7b83efd1da90f17ed3d659f7b))

## [1.21.6](https://github.com/bordumb/dataing/compare/v1.21.5...v1.21.6) (2026-09-27)


### Bug Fixes

* **ee:** scope runbook link feedback to the caller's tenant ([#166](https://github.com/bordumb/dataing/issues/166)) ([d88c701](https://github.com/bordumb/dataing/commit/d88c701086d83fedc687bfdcec772742bcf66082))

## [1.21.5](https://github.com/bordumb/dataing/compare/v1.21.4...v1.21.5) (2026-09-27)


### Bug Fixes

* redact webhook URL secrets from logs, audit records and the webhook list ([#180](https://github.com/bordumb/dataing/issues/180)) ([ca4b3ec](https://github.com/bordumb/dataing/commit/ca4b3ec945920189c20551ea0fe09529953994b1))

## [1.21.4](https://github.com/bordumb/dataing/compare/v1.21.3...v1.21.4) (2026-09-27)


### Bug Fixes

* **core:** connect GCS sources with a scoped HMAC secret and report connection-test failures ([#172](https://github.com/bordumb/dataing/issues/172)) ([0d40614](https://github.com/bordumb/dataing/commit/0d4061402102873045f2be54909404950f02af20))

## [1.21.3](https://github.com/bordumb/dataing/compare/v1.21.2...v1.21.3) (2026-09-27)


### Bug Fixes

* **core:** start every AgentClient LLM call from an empty history ([#167](https://github.com/bordumb/dataing/issues/167)) ([0469d15](https://github.com/bordumb/dataing/commit/0469d153f8df69ba262088f3a0f808a48da306f9))

## [1.21.2](https://github.com/bordumb/dataing/compare/v1.21.1...v1.21.2) (2026-09-27)


### Bug Fixes

* **temporal:** configure worker logging and stop apps building each other on import ([#153](https://github.com/bordumb/dataing/issues/153)) ([29cfe72](https://github.com/bordumb/dataing/commit/29cfe722601fe5059624477e319a8e60d4cdacf5))

## [1.21.1](https://github.com/bordumb/dataing/compare/v1.21.0...v1.21.1) (2026-09-27)


### Bug Fixes

* accept Table models when building datasource schema responses ([#164](https://github.com/bordumb/dataing/issues/164)) ([a99180c](https://github.com/bordumb/dataing/commit/a99180ca4f25244fd44f121e4c374e7e5e9098b3))

# [1.21.0](https://github.com/bordumb/dataing/compare/v1.20.4...v1.21.0) (2026-09-27)


### Features

* **datasources:** render connection form from backend config_schema ([#157](https://github.com/bordumb/dataing/issues/157)) ([20b02b0](https://github.com/bordumb/dataing/commit/20b02b074e5fdbabb9b01e7f4e18d3c9b584b553))

## [1.20.4](https://github.com/bordumb/dataing/compare/v1.20.3...v1.20.4) (2026-09-27)


### Bug Fixes

* **api:** stop logging encryption key and decrypted datasource config ([#158](https://github.com/bordumb/dataing/issues/158)) ([8f44749](https://github.com/bordumb/dataing/commit/8f447490b234229c8445d4739d082d181a43b13c))

## [1.20.3](https://github.com/bordumb/dataing/compare/v1.20.2...v1.20.3) (2026-09-27)


### Bug Fixes

* **infra:** make the backend and frontend images build ([#155](https://github.com/bordumb/dataing/issues/155)) ([593d18d](https://github.com/bordumb/dataing/commit/593d18d4dd047ac4a1fb6d43b6859a3ec538fa8f))

## [1.20.2](https://github.com/bordumb/dataing/compare/v1.20.1...v1.20.2) (2026-09-27)


### Bug Fixes

* validate ad-hoc SQL by dialect; reject webhooks without a secret ([#148](https://github.com/bordumb/dataing/issues/148)) ([8080d4a](https://github.com/bordumb/dataing/commit/8080d4adf12b30428ba0a178f5323e780894711e))

## [1.20.1](https://github.com/bordumb/dataing/compare/v1.20.0...v1.20.1) (2026-09-27)


### Bug Fixes

* **api:** record audit entries for every audited route and auth event ([#152](https://github.com/bordumb/dataing/issues/152)) ([d013433](https://github.com/bordumb/dataing/commit/d013433ab2676220a474ff0202c5e059496ad961))

# [1.20.0](https://github.com/bordumb/dataing/compare/v1.19.0...v1.20.0) (2026-02-01)


### Features

* sets up contributing and github docs (fn-43) ([#111](https://github.com/bordumb/dataing/issues/111)) ([4015460](https://github.com/bordumb/dataing/commit/40154608e9f0ac7c2cadf6a09fd8ac721d3b8225))

# [1.19.0](https://github.com/bordumb/dataing/compare/v1.18.0...v1.19.0) (2026-02-01)


### Features

* **fn-42:** Quickstart documentation and demo infrastructure refactor   ([#110](https://github.com/bordumb/dataing/issues/110)) ([86a816e](https://github.com/bordumb/dataing/commit/86a816e71ceba16e8f1fdae31fc5f7e62857ffc5))

# [1.18.0](https://github.com/bordumb/dataing/compare/v1.17.0...v1.18.0) (2026-01-31)


### Features

* Investigation Snapshot Export and Import (fn-39) ([#107](https://github.com/bordumb/dataing/issues/107)) ([6bf5bab](https://github.com/bordumb/dataing/commit/6bf5bab903dbf00dbc253be6921f506f0b69f753))

# [1.17.0](https://github.com/bordumb/dataing/compare/v1.16.0...v1.17.0) (2026-01-31)


### Features

* PyPI Package Publishing (fn-40) ([#108](https://github.com/bordumb/dataing/issues/108)) ([d972eb7](https://github.com/bordumb/dataing/commit/d972eb77e03f1eaa76c0e3aa1111a46fea344189)), closes [pypa/#action-pypi-publish](https://github.com/bordumb/dataing/issues/action-pypi-publish)

# [1.16.0](https://github.com/bordumb/dataing/compare/v1.15.0...v1.16.0) (2026-01-31)


### Features

* PR/Commit Links in Investigation Output (fn-38) ([#106](https://github.com/bordumb/dataing/issues/106)) ([b790e69](https://github.com/bordumb/dataing/commit/b790e696990376041b7d9763f90d89c075d3a3b8))

# [1.15.0](https://github.com/bordumb/dataing/compare/v1.14.0...v1.15.0) (2026-01-31)


### Features

* Trace-to-Test Codify - Generate Regression Tests from Investigations ([#105](https://github.com/bordumb/dataing/issues/105)) ([2400676](https://github.com/bordumb/dataing/commit/2400676416b306d1c4df5c125de971889cc33d1e))

# [1.14.0](https://github.com/bordumb/dataing/compare/v1.13.0...v1.14.0) (2026-01-29)


### Features

* Fix-It Button - Agent-Proposed Code/SQL Fixes ([#104](https://github.com/bordumb/dataing/issues/104)) ([072aaa5](https://github.com/bordumb/dataing/commit/072aaa56982b38691b7587c8edad07515bc303a4))

# [1.13.0](https://github.com/bordumb/dataing/compare/v1.12.0...v1.13.0) (2026-01-29)


### Features

* Ghost State Hydrator - Remote Investigation State Hydration ([#103](https://github.com/bordumb/dataing/issues/103)) ([494dd5d](https://github.com/bordumb/dataing/commit/494dd5d0a233a81f558a821e7441329c0be02c44))

# [1.12.0](https://github.com/bordumb/dataing/compare/v1.11.0...v1.12.0) (2026-01-28)


### Features

* **agents:** add code context injection for investigation agents ([#102](https://github.com/bordumb/dataing/issues/102)) ([0fca0bf](https://github.com/bordumb/dataing/commit/0fca0bfd269aa771d9ee509ec11cee76dfc5f937))

# [1.11.0](https://github.com/bordumb/dataing/compare/v1.10.0...v1.11.0) (2026-01-28)


### Features

* Git Integration for Pipeline Change Detection ([#101](https://github.com/bordumb/dataing/issues/101)) ([58482a3](https://github.com/bordumb/dataing/commit/58482a3d13b2786770d2e82d870f014f077c659b))

# [1.10.0](https://github.com/bordumb/dataing/compare/v1.9.0...v1.10.0) (2026-01-28)


### Features

* **notebook:** add investigation history, replay, and compare commands ([#100](https://github.com/bordumb/dataing/issues/100)) ([483ee8d](https://github.com/bordumb/dataing/commit/483ee8d47964bd1786d393db53e31725f6d281c6))

# [1.9.0](https://github.com/bordumb/dataing/compare/v1.8.0...v1.9.0) (2026-01-28)


### Features

* **notebook:** add interactive lineage graph visualization ([#99](https://github.com/bordumb/dataing/issues/99)) ([068b5b7](https://github.com/bordumb/dataing/commit/068b5b771347d2e26a1b69ec884aa748d18b556c))

# [1.8.0](https://github.com/bordumb/dataing/compare/v1.7.1...v1.8.0) (2026-01-27)


### Features

* add dataset-to-repository mapping system ([#96](https://github.com/bordumb/dataing/issues/96)) ([84e2cd0](https://github.com/bordumb/dataing/commit/84e2cd0d9b8c31b3a18db48924790e23e5f79145))

## [1.7.1](https://github.com/bordumb/dataing/compare/v1.7.0...v1.7.1) (2026-01-27)


### Bug Fixes

* followup to 94 ([#95](https://github.com/bordumb/dataing/issues/95)) ([f6a2107](https://github.com/bordumb/dataing/commit/f6a2107a75a9ce28e3ed77dac18432d0f0f409bf))

# [1.7.0](https://github.com/bordumb/dataing/compare/v1.6.0...v1.7.0) (2026-01-27)


### Features

* **cli:** add interactive ask command with REPL mode ([#94](https://github.com/bordumb/dataing/issues/94)) ([c0c330b](https://github.com/bordumb/dataing/commit/c0c330b3e0fd3d8c2f555e2eed655cca34dbc5a4))

# [1.6.0](https://github.com/bordumb/dataing/compare/v1.5.0...v1.6.0) (2026-01-27)


### Features

* **cli:** add export command for investigation reports ([#91](https://github.com/bordumb/dataing/issues/91)) ([944213c](https://github.com/bordumb/dataing/commit/944213cab42c57828f19bebc152205bee5731465))

# [1.5.0](https://github.com/bordumb/dataing/compare/v1.4.0...v1.5.0) (2026-01-27)


### Features

* **cli:** add --date flag to match GUI anomaly_date parameter ([#89](https://github.com/bordumb/dataing/issues/89)) ([c7a4f7a](https://github.com/bordumb/dataing/commit/c7a4f7aaf711e2854690a4d76fdab436928abd00)), closes [#1](https://github.com/bordumb/dataing/issues/1) [#2](https://github.com/bordumb/dataing/issues/2)

# [1.4.0](https://github.com/bordumb/dataing/compare/v1.3.0...v1.4.0) (2026-01-22)


### Features

* **ui:** add datasource/dataset picker to policy override dialog ([#79](https://github.com/bordumb/dataing/issues/79)) ([2856769](https://github.com/bordumb/dataing/commit/28567694173f2987aab9ccac45fdd0ed189c2591))

# [1.3.0](https://github.com/bordumb/dataing/compare/v1.2.1...v1.3.0) (2026-01-21)


### Features

* SDK Notebook Ecosystem - Epics fn-18 through fn-22 ([#77](https://github.com/bordumb/dataing/issues/77)) ([490dcbf](https://github.com/bordumb/dataing/commit/490dcbf5be6a0b59f16ac8915345e458462c0c51))

## [1.2.1](https://github.com/bordumb/dataing/compare/v1.2.0...v1.2.1) (2026-01-20)


### Bug Fixes

* **docs:** use venv for Vercel docs build to avoid uv conflict ([11acdc0](https://github.com/bordumb/dataing/commit/11acdc0ec0794bae24addfc930ad948b575485ed))

# [1.2.0](https://github.com/bordumb/dataing/compare/v1.1.0...v1.2.0) (2026-01-20)


### Features

* SDK, Notebook, and JupyterLab ecosystem ([#76](https://github.com/bordumb/dataing/issues/76)) ([b952526](https://github.com/bordumb/dataing/commit/b95252645bad9d002a45655b6235716481d1b0d9))

# [1.1.0](https://github.com/bordumb/dataing/compare/v1.0.0...v1.1.0) (2026-01-19)


### Features

* add principal-bound query execution infrastructure ([f2d0b64](https://github.com/bordumb/dataing/commit/f2d0b645533a1f814851412c90efa1bc09071743))

# 1.0.0 (2026-01-18)


### Bug Fixes

* **adapters:** address code quality issues in SQLite adapter ([997d558](https://github.com/bordumb/dataing/commit/997d5583973e86f71557a0f163d9762c9fb9ef00))
* add all missing audit_logs columns idempotently ([2f634d2](https://github.com/bordumb/dataing/commit/2f634d21058e47f0319cf2a805920e40f657219d))
* add CHECK constraint on comment_type column ([7d6240f](https://github.com/bordumb/dataing/commit/7d6240f6ca9b7ea1223cfa70b2c763cabe3d8680))
* add dataset existence verification to comment creation ([1c14daa](https://github.com/bordumb/dataing/commit/1c14daa110dbe220a0f2f348c8fd339c6fcd4cdd))
* add datasets migration to just demo command ([a497b31](https://github.com/bordumb/dataing/commit/a497b316ea86bb86b642cc6d336c78a0b65acb29))
* add datasource_type to get_dataset_by_id and validate limit param ([872b1f8](https://github.com/bordumb/dataing/commit/872b1f8d81237949d4b316c3b895a3d0c4d20c3b))
* add external_id and is_scim_managed columns to teams table ([268fd6c](https://github.com/bordumb/dataing/commit/268fd6c07f609aec7264f6c4762801dd1cfbf6c9))
* add missing auth migrations to justfile demo command ([5085ef3](https://github.com/bordumb/dataing/commit/5085ef302b68738b2f444084d5dde92df4086adf))
* add missing shadcn command component ([4c28e45](https://github.com/bordumb/dataing/commit/4c28e45e6d37675473360f09041b53187dc1ae17))
* add missing Switch UI component ([b1ee996](https://github.com/bordumb/dataing/commit/b1ee9964a2ee6bc877bac8d413d55454efcbe05b))
* add proper response model and filter support to dataset list ([6337c6e](https://github.com/bordumb/dataing/commit/6337c6e7a8194564f90ef0eaf88715e9b48c247f))
* add Protocol types for GatherContextStep dependencies ([142ab42](https://github.com/bordumb/dataing/commit/142ab421e8189a87e638ccc5e41c2bea89753012))
* add Railway deployment config and app entrypoint ([c9c4c9a](https://github.com/bordumb/dataing/commit/c9c4c9af06c080177e171d5d3f47633ed798f334))
* add retry logic for database connection during startup ([db0d8e9](https://github.com/bordumb/dataing/commit/db0d8e9ccf0a719db350e0334a59599ec8d4affe))
* add tenant isolation to SCIM user repository methods ([42617b7](https://github.com/bordumb/dataing/commit/42617b7f5900ef4bdbcaa974fac482468bc754ce))
* add updated_at trigger to datasets table ([4343d3f](https://github.com/bordumb/dataing/commit/4343d3fc678896ee238fe4e5ae1c0ca00759d8cf))
* add updated_at trigger to schema_comments migration ([c3e5055](https://github.com/bordumb/dataing/commit/c3e5055c596ccb8a018bd87986289721a3f0eae1))
* add vote toggle support for comments ([7f92995](https://github.com/bordumb/dataing/commit/7f9299551f528d9e822e7dc055bfb611c16bae2a))
* address code review feedback on response models ([b92c787](https://github.com/bordumb/dataing/commit/b92c787a4ad1a676bcc81e88c47c376270ed3f4c))
* audit routes use auth dependency instead of missing db_pool ([5f0caf6](https://github.com/bordumb/dataing/commit/5f0caf6f39bea26b1f231cdb66fe8753b563b5a8))
* **audit:** improve repository tests and code quality ([154c8c9](https://github.com/bordumb/dataing/commit/154c8c97df52c49fa1647fa2424a9d00d7ccdd5f))
* **auth:** add verify_jwt to /me/orgs endpoint ([c003bf5](https://github.com/bordumb/dataing/commit/c003bf572921aa206a7243bce082a92920b3feb7))
* **auth:** fetch orgs on mount so OrgSelector appears ([2ffdc9d](https://github.com/bordumb/dataing/commit/2ffdc9d3848b975b35eecdf8879f812b67cfe8c1))
* **auth:** persist org info when switching organizations ([df054ae](https://github.com/bordumb/dataing/commit/df054ae96b7271f139ca88d145f26aaf00ee596f))
* **auth:** remove page reload on org switch ([6014349](https://github.com/bordumb/dataing/commit/6014349e5927a3b07bc4668401a995c6771367db))
* **auth:** use correct property name 'org' in OrgSelector ([bdef008](https://github.com/bordumb/dataing/commit/bdef008b6e9d9bbfd444d67a8ca6e841d19f28b5))
* **auth:** use verify_jwt consistently on /me endpoint ([528fe12](https://github.com/bordumb/dataing/commit/528fe12038af3184c4fad1428c9ef1613f01bc12))
* **bond:** add None checks for qdrant payload access ([04532bd](https://github.com/bordumb/dataing/commit/04532bd020a60ca700cba50c8f8aef6d353e2237))
* **bond:** store tools for dynamic agent creation ([15387cc](https://github.com/bordumb/dataing/commit/15387cca3d92964e21cac33d43a57218660e37fe))
* **ci:** add migrations and fix integration tests ([a96c3ab](https://github.com/bordumb/dataing/commit/a96c3ab90801724a0dd50533b915be851078dcad))
* **ci:** run tests per-package to avoid conftest conflicts ([b35c287](https://github.com/bordumb/dataing/commit/b35c287757df18f6f3407d239a1d3d951ba5d683))
* **ci:** update frontend workflow paths to frontend/app/ ([fd220ba](https://github.com/bordumb/dataing/commit/fd220bab2845b028d1d270276543da1347683e4d))
* configure semantic-release for Python monorepo ([8c555d7](https://github.com/bordumb/dataing/commit/8c555d7486f08ec640717623d36e80bb40171e47))
* convert UUIDs to strings at database boundary in audit repo ([fd80af9](https://github.com/bordumb/dataing/commit/fd80af9053e482a5fe1f6cf774e62efaf2c32ad6))
* correct migration file name in justfile ([409d5f6](https://github.com/bordumb/dataing/commit/409d5f63b1638fdf35398445d8bbc769bea99064))
* create isolated VoteButtons component with proper toggle logic ([89f233a](https://github.com/bordumb/dataing/commit/89f233a0c2c3f529c3548b7057641c377557e92c))
* **dataing:** integrate SchemaLookupAdapter into gather_context ([c392870](https://github.com/bordumb/dataing/commit/c392870182a8dc96a476e75b328761f2346cc28b))
* **db:** add missing trigger and handle table conflict ([0f02e92](https://github.com/bordumb/dataing/commit/0f02e927a231770634630828b5c4066f2881e319))
* **db:** pass UUIDs directly to asyncpg for UUID columns ([5cb9956](https://github.com/bordumb/dataing/commit/5cb9956162aca2ee2a92605b04648c9aae0cf9ef))
* **demo:** add missing migrations 018-022 to justfile ([5bac128](https://github.com/bordumb/dataing/commit/5bac128981b22def5a4c10e2a28d8c70e10bbe48))
* **demo:** add notifications migration to demo setup ([ddd7540](https://github.com/bordumb/dataing/commit/ddd75402d737946c1f3c50f7d92ec0b3f4bb43ed))
* **deploy:** add vercel.json for pnpm and correct paths ([4c6807e](https://github.com/bordumb/dataing/commit/4c6807e6ce0b33ce5200c08eaac30e9bb7ec8680))
* **deploy:** rename packages/ to frontend/ for Vercel ([96087cd](https://github.com/bordumb/dataing/commit/96087cd71edcb52e0dadacdb6a1aa318481307e6))
* disable redirect_slashes app-wide to preserve auth headers ([85fe6c4](https://github.com/bordumb/dataing/commit/85fe6c4a8b7206ed390fdb5892849d1cc937854f))
* **docs:** add debug ls and explicit config path ([1478dd0](https://github.com/bordumb/dataing/commit/1478dd0ac0d4021bd5aed749ee7ca9da57c0f73f))
* **docs:** inline pip install in Vercel build command ([62850cc](https://github.com/bordumb/dataing/commit/62850cc36c3e190c05da6b7b32e437697e9fcd8b))
* **docs:** simplify Vercel config (requires Root Directory = docs) ([5d65333](https://github.com/bordumb/dataing/commit/5d653333618f0e0b890ae252c35fdfeb762e4fca))
* **docs:** use python -m mkdocs for Vercel build ([34ad4f1](https://github.com/bordumb/dataing/commit/34ad4f16d74b188af2ef4f27cf3a9437e26a1547))
* **ee-tests:** fix EE unit test fixtures for auth context ([e50acfe](https://github.com/bordumb/dataing/commit/e50acfe18b9632abc096cb44cef750cf322cd176))
* enable audit logging for team routes ([5e645ce](https://github.com/bordumb/dataing/commit/5e645ce70828c778cfd2c39d3acd199ea7f97442))
* enable dark mode for Jaeger UI ([bb7bbe4](https://github.com/bordumb/dataing/commit/bb7bbe43a274d125999c60908f9dcfd5b5de7e9c))
* enhance prompts to focus on specific metric anomaly ([9e6fd53](https://github.com/bordumb/dataing/commit/9e6fd53ae14f4ae5a7daf2352972ffa9160729ad))
* feedback buttons click handling and enter key support ([5884d8a](https://github.com/bordumb/dataing/commit/5884d8a4af91c6277341f1858d305638bf10f5e8))
* **frontend:** resolve TypeScript build errors for Vercel deployment ([4cda577](https://github.com/bordumb/dataing/commit/4cda577b6191f76ffced5ba342317e3045ee855d))
* **frontend:** standardize DatePicker button height to h-10 ([c3e0e12](https://github.com/bordumb/dataing/commit/c3e0e12b63952ca35b518fb35e10fcf8293d8d7a))
* improve auto-sync logging with structured logging and success log ([7d05a0d](https://github.com/bordumb/dataing/commit/7d05a0df8a8119e86b6a7e3ea2bb103e6da49f0d))
* improve dataset repository performance and error handling ([53b8bc7](https://github.com/bordumb/dataing/commit/53b8bc740e692a9f98bb4252eb790faa9bcd20cc))
* improve hypothesis query generation and branch merge logic ([03099b6](https://github.com/bordumb/dataing/commit/03099b6c7658d94877dc0335ddba0b707a255ba0))
* improve investigation quality with column-specific guidance ([1d411c3](https://github.com/bordumb/dataing/commit/1d411c33fbb41611bfae11f4d3b6ce7c79e5cda6))
* improve just demo and demo-stop reliability ([48cf688](https://github.com/bordumb/dataing/commit/48cf6883c532b3f3a051fad67b594a175f6f28c6))
* improve schema comments route security and validation ([86e11b1](https://github.com/bordumb/dataing/commit/86e11b10740b9891ae76675fe6c1816123771f9f))
* improve type safety in comment types ([4781196](https://github.com/bordumb/dataing/commit/4781196cb556f2d1a414e551e4e5f7459451824f))
* include generated investigations API in git for Vercel build ([404a59d](https://github.com/bordumb/dataing/commit/404a59d1343e11da6a9d25829dcbd8ca5fd05906))
* increase JWT access token expiration to 24 hours ([eafd658](https://github.com/bordumb/dataing/commit/eafd6584bda97ac5800badd7190889e65df90171))
* initialize FeedbackAdapter in lifespan function ([4082805](https://github.com/bordumb/dataing/commit/40828051ab2a5c54cd3560c3aa59aa4cbc5fae49))
* integrate JWT auth with existing routes and fix schema migration ([a22bd78](https://github.com/bordumb/dataing/commit/a22bd785f2e3563fee6ca21a715bbe2242e3c344))
* **investigation:** resolve workflow completion and branch head update issues ([f17c3be](https://github.com/bordumb/dataing/commit/f17c3bec00fa09dc9973534ea4a172625d4fbb2b))
* **issues:** align form fields consistently on IssueCreate page ([3d9b0df](https://github.com/bordumb/dataing/commit/3d9b0df13cab2299d93283eb55562e1f26a40733))
* **landing:** position logo images with absolute coordinates ([722f7ad](https://github.com/bordumb/dataing/commit/722f7ada0c2f16368224efd0feb69e0ae51fc16d))
* **maistro:** wire branching end-to-end and fix semantics ([8048c2e](https://github.com/bordumb/dataing/commit/8048c2e080e5d9b2cae5c8145bf7ac9df18302a1))
* make audit_logs migration idempotent for schema evolution ([cf6f2f2](https://github.com/bordumb/dataing/commit/cf6f2f2f72185d073a2a1c75e8c551e3d86ea597))
* makes schema work on frontend dataset page ([da15c0d](https://github.com/bordumb/dataing/commit/da15c0d3eb8252828625cffd39ddebd6fbac1855))
* **migrations:** use UUID type for resource_id in audit_logs ([e4ab5ff](https://github.com/bordumb/dataing/commit/e4ab5ff79290fe54ad8162b903c9f41cdb879654))
* move Railway deployment config to repo root for monorepo support ([ab0d67a](https://github.com/bordumb/dataing/commit/ab0d67a31bd8ff926d36101e012c7106c44541f1))
* protocol test and align pre-commit with CI paths ([37a92b4](https://github.com/bordumb/dataing/commit/37a92b41832161ce2d7927c77cd952f61064358d))
* redirect to home when user lacks admin page access ([a30a32e](https://github.com/bordumb/dataing/commit/a30a32e8a1462e27f3b0258e347d88406dadb004))
* remove error line from mastro pyproject ([ad3fef3](https://github.com/bordumb/dataing/commit/ad3fef344ffd8ea949a01536d06a42ad1af5d301))
* remove unnecessary type ignore comment in step protocol tests ([16d828b](https://github.com/bordumb/dataing/commit/16d828b04fc410dd1fa14faf516fb74a102ac331))
* remove unused parameters in AnthropicClient ([881f5c0](https://github.com/bordumb/dataing/commit/881f5c061fe5e23f41e6254b8f1d49af36e49e02))
* rename hyp param to hypothesis in AgentClient for orchestrator compat ([018e051](https://github.com/bordumb/dataing/commit/018e0516cd5011f4ea6dbfa709a5be7e540344de))
* resolve auth issues on admin pages ([25ec75f](https://github.com/bordumb/dataing/commit/25ec75fc226e01a45986df58d226845741fc2a52))
* resolve circular import in entitlements config ([1138a1e](https://github.com/bordumb/dataing/commit/1138a1ee9256259ab85f022acf0bc780e5dab664))
* resolve frontend auth issues and grant admin scope to owner/admin roles ([aea3ddc](https://github.com/bordumb/dataing/commit/aea3ddc2ca935cd22ab628b8928777460a427fa3))
* resolve mypy type error in generate_query ([18106c3](https://github.com/bordumb/dataing/commit/18106c3ef650f2ae51cfd7355b34bde56061ad64))
* resolve N+1 query in schema comment indicators ([e9d7ed6](https://github.com/bordumb/dataing/commit/e9d7ed6bec5df5e00722cb4ab65015763d83cb4e))
* resolve ruff and mypy type checking errors ([6f2d2f6](https://github.com/bordumb/dataing/commit/6f2d2f6b30bfb35c10af88a7f018625627a6fc17))
* resolve undefined variables in app-sidebar.tsx ([5d035b8](https://github.com/bordumb/dataing/commit/5d035b85f9d225a1c14dab179e5964a3d0b2856b))
* restore demo toggles for plan tiers and user roles ([23f9501](https://github.com/bordumb/dataing/commit/23f9501992a7ac9cc6a7f9d1fa2ede1a9aab9b4f))
* **temporal:** fix date handling and JSON serialization in Temporal activities ([a433001](https://github.com/bordumb/dataing/commit/a433001dd41856b49e40733d84d3538a69d1e644))
* **temporal:** remove outdated worker.py (use temporal_worker.py instead) ([bf62724](https://github.com/bordumb/dataing/commit/bf6272439419798685e5726d1c5564c28b889b9b))
* **tests:** fix remaining dataing test failures ([483d269](https://github.com/bordumb/dataing/commit/483d269db4b4f86fba6f454f9682cac4d88c3681))
* **tests:** update dataing tests for API changes ([e832b06](https://github.com/bordumb/dataing/commit/e832b06383fc914a7207dd1193d9b827f43e6a01))
* **tests:** update tests for Temporal-based investigation routes ([1787039](https://github.com/bordumb/dataing/commit/1787039bfa4a733f0611c5a667e914063dc225f9))
* **tests:** use DATABASE_URL env var in integration tests ([cb0dcec](https://github.com/bordumb/dataing/commit/cb0dcec9798fcb8a0176cf2c1a9d1bf5e35e6e60))
* update AnthropicModel init for pydantic-ai v1.x API ([fdc38c8](https://github.com/bordumb/dataing/commit/fdc38c87d2b50fe4b47834084d346de33c78edc9))
* update app URL from dataing.io to dataing.dev ([33c017d](https://github.com/bordumb/dataing/commit/33c017dd01b2eb457e9976e0555e1f7ca10680c2))
* update remaining test imports to use agents package ([e96ffeb](https://github.com/bordumb/dataing/commit/e96ffeb343c18cdaa3e40d52553a57778e05bbd9))
* update remaining tests to use dataset_ids ([53d21e6](https://github.com/bordumb/dataing/commit/53d21e62ff517282ff9d8fa1a3c5330504b21d7c))
* update to pydantic-ai v1.x API ([a4bf5ce](https://github.com/bordumb/dataing/commit/a4bf5ced1091dab78793d62339a7ae3e4466e552))
* **usage:** record investigation start for usage tracking ([5e7a85f](https://github.com/bordumb/dataing/commit/5e7a85fabcf98ed1cf0f2f97e60f1a43e09b9b51))
* use deterministic UUIDs for feedback targets ([5e5127c](https://github.com/bordumb/dataing/commit/5e5127ce7a8951583e2f612115056c9bfccce516))
* use empty string for root routes with redirect_slashes=False ([5b894eb](https://github.com/bordumb/dataing/commit/5b894ebed798f945f8b5909a633904c13c483576))
* use generated types and consistent query keys for comments ([e6233f2](https://github.com/bordumb/dataing/commit/e6233f2a0c1e9b5cb8b817618e1314c941fcc19d))
* use JWT auth dependency in teams and users routes ([a22c330](https://github.com/bordumb/dataing/commit/a22c330406f8813f663f67d2c3828dacf5deb119))
* use PromptedOutput mode for chain-of-thought reasoning ([bcdd5c1](https://github.com/bordumb/dataing/commit/bcdd5c1c99c41aeec4acbd348c4d6aeb9e1c0916))
* use raw stream() to capture tool calls and thinking events ([59fe4bf](https://github.com/bordumb/dataing/commit/59fe4bf6b9d37832d11cf854041949d4961de817))
* use Response class for 204 status code endpoints ([8a2c705](https://github.com/bordumb/dataing/commit/8a2c70550e455fd39f53f2cb2a71b2024eabfc54))
* use VITE_API_URL in auth API client for cross-domain requests ([d02e702](https://github.com/bordumb/dataing/commit/d02e70209582f4607d7595b398a2f018786ecfc5))


### Features

* **adapters:** add PostgreSQL investigation repository implementation ([34192d5](https://github.com/bordumb/dataing/commit/34192d500440e9b596085606c858823c43aaa1a0))
* **adapters:** add SQLite adapter implementation ([5049ad2](https://github.com/bordumb/dataing/commit/5049ad2dcb707f9433dc461e1f0631f234d5a703))
* **adapters:** add SQLITE to SourceType enum ([e221f3b](https://github.com/bordumb/dataing/commit/e221f3b9fbf1a7fec7c50b2e1fe61d41412bcfb9))
* **adapters:** add SQLite type mappings ([d2078a5](https://github.com/bordumb/dataing/commit/d2078a544125ee69a4dd9b43b01370c1846f2d02))
* **adapters:** include SQLITE in database source category ([ab8195a](https://github.com/bordumb/dataing/commit/ab8195a6e030ec6006d272e1cba328bbfab1afa8))
* add API routes for teams, tags, and permissions ([4a4f349](https://github.com/bordumb/dataing/commit/4a4f349ceed32ba1ba94f446698ca16514513782))
* add backend deployment config and API URL support ([b54088e](https://github.com/bordumb/dataing/commit/b54088e2db707f79b1edd363f714c245f704dc6a))
* add comment API clients ([1910e23](https://github.com/bordumb/dataing/commit/1910e23305701b984f1772d9a80e2bdf01fab1bf))
* add comment indicator to schema tab ([94aa183](https://github.com/bordumb/dataing/commit/94aa183751af8f11c4212e44d5f4e177d34aead3))
* add comment type definitions ([059aa39](https://github.com/bordumb/dataing/commit/059aa39f816a5b20b371c2d8432564d0eadb3c7b))
* add comment UI components ([8c63cab](https://github.com/bordumb/dataing/commit/8c63cab38e217a11d18b1a27309603c931da62a2))
* add comment voting API ([0bdc449](https://github.com/bordumb/dataing/commit/0bdc4491d754b78fcc3efa16e8e6a7fcf4f92183))
* add comment_votes table migration ([b66939f](https://github.com/bordumb/dataing/commit/b66939f83f248c177226e3039b8df3a455666d87))
* add dataset API endpoints ([fb2895e](https://github.com/bordumb/dataing/commit/fb2895e269d5a9356c00c79d6994a7b843d7178b))
* add dataset list and detail pages ([0273cff](https://github.com/bordumb/dataing/commit/0273cffcc44f5110a6d0393c160eff0f5602200c))
* add dataset repository methods to AppDatabase ([9901851](https://github.com/bordumb/dataing/commit/990185132f267af2849aa11520122a9a0dd05b72))
* add dataset routes ([1b4471d](https://github.com/bordumb/dataing/commit/1b4471da163cbafb3988b7a30bd83cebe42f6b8c))
* add datasets table migration ([a7d100c](https://github.com/bordumb/dataing/commit/a7d100c09fdeaeec9728262ff8e6437497e4562e))
* add email-first SSO login components ([f62a36f](https://github.com/bordumb/dataing/commit/f62a36f4496b8b848537a148f0246110143c1cc6))
* add formatNumber, formatRelativeTime utils and DatasetLink component ([50e0d7e](https://github.com/bordumb/dataing/commit/50e0d7e66f9d972692c91dc2a296237078cf93ac))
* add frontend dataset API hooks ([17d1de6](https://github.com/bordumb/dataing/commit/17d1de67e9060af4a086702554283b7606197a9e))
* add frontend pages for RBAC management ([bac1c6e](https://github.com/bordumb/dataing/commit/bac1c6ef36136d90adf0c2aad641d0ec7f535747))
* add full-spectrum streaming with lifecycle events and utils ([11bd700](https://github.com/bordumb/dataing/commit/11bd7003a83a572db4efd872854813493fdd3a26))
* add knowledge comments API ([ffd0730](https://github.com/bordumb/dataing/commit/ffd0730b9342912afd989d8575e2a6b0ab6d37cd))
* add Knowledge tab to dataset detail page ([a56b108](https://github.com/bordumb/dataing/commit/a56b1084e0913aa3355fa830fa058db6c8967469))
* add knowledge_comments table migration ([b14a7f2](https://github.com/bordumb/dataing/commit/b14a7f26f4038a5f0a50ae4d733bedfbc828aca2))
* add PartStartEvent and ToolCallPartDelta streaming support ([a90ab5f](https://github.com/bordumb/dataing/commit/a90ab5fb289dd10cb5becd6ecc4d5ca2f5e82034))
* add password reset with extensible adapter pattern ([3d4d4eb](https://github.com/bordumb/dataing/commit/3d4d4ebf4bcf25242d1320efa8dbe0e46f191248))
* add permission evaluation service ([958e5a9](https://github.com/bordumb/dataing/commit/958e5a92711179ea67fe213ff49f956b572e8479))
* add permissions repository ([d827269](https://github.com/bordumb/dataing/commit/d827269de0dc752c6d328ed871946010e0523790))
* add pgvector memory backend with tenant isolation ([a0981dd](https://github.com/bordumb/dataing/commit/a0981dd4f29c08252db118319ba98813373a4f69))
* add Phase 3 RBAC and admin UI features ([c9ace62](https://github.com/bordumb/dataing/commit/c9ace620004086d61cb0aa41f167d545d64ed224))
* add Pydantic AI response models with validators ([cd4adca](https://github.com/bordumb/dataing/commit/cd4adca80ff354842e074b1d35ebdbdfb798ff5d))
* add RBAC core domain types ([8b03b0d](https://github.com/bordumb/dataing/commit/8b03b0dfc60f20a65ce397ffb6c87eb272c764c3))
* add RBAC database tables (teams, tags, permissions) ([f992632](https://github.com/bordumb/dataing/commit/f99263287be45bb387e88d6e644fb708a7b57619))
* add RBAC permission filtering to investigation routes ([c5322c2](https://github.com/bordumb/dataing/commit/c5322c2635b01bb844bc96d00581ddf78df9c611))
* add schema comments API routes ([f407a3d](https://github.com/bordumb/dataing/commit/f407a3db2eaa7aa3a2c0f2c77162f2d90e4d8932))
* add schema comments repository methods ([790d7c4](https://github.com/bordumb/dataing/commit/790d7c4dae1ac1df58fa0f54dbc8712e6f027d93))
* add schema_comments table migration ([8b721b0](https://github.com/bordumb/dataing/commit/8b721b0d92694f0e871e20143054669b61b47273))
* add SCIM 2.0 provisioning endpoints ([32ea2ce](https://github.com/bordumb/dataing/commit/32ea2ce24196a7a0e7e0f7f342520bcae9a1805d))
* add SCIM group repository for teams/roles ([74a8224](https://github.com/bordumb/dataing/commit/74a8224d95c7de7dc04cfb6aef358219b79064e6))
* add SCIM user repository ([1b63d93](https://github.com/bordumb/dataing/commit/1b63d930fc8ec135d337226fa59099d1bedac096))
* add See Datasets button to datasource table ([3844715](https://github.com/bordumb/dataing/commit/38447154232c91ba4d501124895d94f40fdbb4a4))
* add SSO admin settings pages ([28ce12e](https://github.com/bordumb/dataing/commit/28ce12e2c73ebecceaa8511c08fb00eb2dcaf9fc))
* add SSO routes and sidebar navigation ([da95bf3](https://github.com/bordumb/dataing/commit/da95bf38985be07d71e119cf79f4dcac4fc413f2))
* add sync endpoint and dataset list for datasources ([4daf573](https://github.com/bordumb/dataing/commit/4daf573c58e91062b94470cff5714c1b0e25c6ae))
* add tags repository ([532e537](https://github.com/bordumb/dataing/commit/532e5371012c2007fced37c9f3026b1e023cdc07))
* add teams repository ([af3f2cb](https://github.com/bordumb/dataing/commit/af3f2cba6d7e43df6b2880b3e67183f5fc01254e))
* **agents:** create AgentClient facade ([436007e](https://github.com/bordumb/dataing/commit/436007eb2ce77157fde08ed03dc5e2b426273708))
* **agents:** create agents package structure ([5a41c2f](https://github.com/bordumb/dataing/commit/5a41c2fc822b3bd26061b118f4ff50a38c72c065))
* **agents:** extract prompts into modular files ([01f0087](https://github.com/bordumb/dataing/commit/01f008767fc9579defe11394a7fc8fe2a3fb8abe))
* **agents:** move response models to agents package ([7182fe9](https://github.com/bordumb/dataing/commit/7182fe92c8dca9908bd44b2d23c79e6066c00892))
* **api:** add unified investigation API layer (Phase 7) ([5ca7e16](https://github.com/bordumb/dataing/commit/5ca7e168e75559979029f25b6d84d6c9c17b622d))
* audit logging and plan-based feature gating ([#24](https://github.com/bordumb/dataing/issues/24)) ([ae6eed3](https://github.com/bordumb/dataing/commit/ae6eed304f8833e88d14d01505f21e28c18bebd8))
* **audit:** add [@audited](https://github.com/audited) decorator ([3773d6b](https://github.com/bordumb/dataing/commit/3773d6bbf4841a4b5475642275bf52f6a223432f))
* **audit:** add [@audited](https://github.com/audited) decorator to all write routes ([d54a0bc](https://github.com/bordumb/dataing/commit/d54a0bca88948c96ec96b5b46d57ab4d111975fb))
* **audit:** add [@audited](https://github.com/audited) decorator to teams routes ([b8f99d4](https://github.com/bordumb/dataing/commit/b8f99d4cbbb71000b8be99d436a7a4a4bdfff007))
* **audit:** add audit log API routes ([3bff88c](https://github.com/bordumb/dataing/commit/3bff88c586878e92f657d128b85b9a429d4aaae2))
* **audit:** add audit log settings component ([66bd6c0](https://github.com/bordumb/dataing/commit/66bd6c0a4d029a61738594be8bb5380a3702fdcb))
* **audit:** add audit log settings component and fix auth types ([005be6c](https://github.com/bordumb/dataing/commit/005be6c45994f0c92acda463e6a3fecad2352fda))
* **audit:** add audit log tab to admin page ([ffb4d46](https://github.com/bordumb/dataing/commit/ffb4d4688780944d330a97c71dd6b1ffc5d18356))
* **audit:** add audit log types ([df18881](https://github.com/bordumb/dataing/commit/df18881ea7ab3f597cc58643413c01de1c92f794))
* **audit:** add audit repository ([4c6a98f](https://github.com/bordumb/dataing/commit/4c6a98fbe533bc956e9fa838ea4484c918f2ab5a))
* **audit:** add audit_logs table migration ([83d74eb](https://github.com/bordumb/dataing/commit/83d74eb2ed5d8fdeb93225f517c36d3ede0ba118))
* **audit:** add Kubernetes CronJob for retention cleanup ([36ba5c7](https://github.com/bordumb/dataing/commit/36ba5c7ad8a6d29c89bd7e8c4d12a643a17a629d))
* **audit:** wire up audit repository in app lifespan ([c86df35](https://github.com/bordumb/dataing/commit/c86df35955b0b930082045a9f45fc31b06bf6094))
* **auth:** add auth database schema with org/team hierarchy ([4b6c77f](https://github.com/bordumb/dataing/commit/4b6c77f7ca82e001be09d949ba6db2526bccb9ea))
* **auth:** add auth domain types (User, Org, Team, Token) ([cbef881](https://github.com/bordumb/dataing/commit/cbef88176196a5f2699395bb7a822ea8cd7a59fa))
* **auth:** add AuthRepository protocol ([acfb4ed](https://github.com/bordumb/dataing/commit/acfb4ed19dbd72e657fe09f02948033a3a021cc7))
* **auth:** add AuthService for login and registration ([9b5fb91](https://github.com/bordumb/dataing/commit/9b5fb914748d4be5c7f25ab01917db734b8ee773))
* **auth:** add JWT authentication middleware with role checking ([1483dc8](https://github.com/bordumb/dataing/commit/1483dc8499f40a4125ef4495164502bc7cb5d8e9))
* **auth:** add JWT token service with access/refresh tokens ([acefa20](https://github.com/bordumb/dataing/commit/acefa20c2b6766cad1703d0cd577b21c152887cf))
* **auth:** add login, register, and refresh API endpoints ([8c3bc4d](https://github.com/bordumb/dataing/commit/8c3bc4d78fd8415c21d9ffa76a8f99a7d566835c))
* **auth:** add multi-adapter password recovery system ([00b5f97](https://github.com/bordumb/dataing/commit/00b5f975caa63d40135ed4a6708cd2740d531143))
* **auth:** add password hashing with bcrypt ([e6ccc6d](https://github.com/bordumb/dataing/commit/e6ccc6d63b8ffc1f9419043020909eb10d842449))
* **auth:** add PostgresAuthRepository implementation ([23c57af](https://github.com/bordumb/dataing/commit/23c57affaac8ca1e9072e50452e9593cd5f486c5))
* **auth:** add RoleGuard component and protect admin routes ([f8d9a22](https://github.com/bordumb/dataing/commit/f8d9a22da75bdfd9cc7ff2893caea8f391d53bb4))
* auto-sync datasets on datasource creation ([24e30ba](https://github.com/bordumb/dataing/commit/24e30ba921e6e083ab3847d18b5d256b1dbd74a0))
* **automation:** add automation rules engine (fn-14.10) ([4f945e2](https://github.com/bordumb/dataing/commit/4f945e24634111bf4de55846027fa5ab9bc01c0a))
* **bond:** add schema lookup protocol ([76213e1](https://github.com/bordumb/dataing/commit/76213e1f129580441c26d659c0422a9d7aa3aaf0))
* **bond:** add schema tool functions ([8d2df82](https://github.com/bordumb/dataing/commit/8d2df8253768586d128f3b48f0adb0850b003ec4))
* **bond:** add schema tool pydantic models ([f366d5d](https://github.com/bordumb/dataing/commit/f366d5dfb63b36cf3d64a5553140718f11c38bf0))
* **bond:** create BondStep base class for AI-powered steps ([6e344bf](https://github.com/bordumb/dataing/commit/6e344bf59e8b5f8c92f00a8e980923a8c058f6d2))
* configure separate Vercel deployments for app and landing ([bb28ca0](https://github.com/bordumb/dataing/commit/bb28ca0554498b36240819fc10d4c06b4927a3b4))
* consolidate investigation orchestration with e2e tests ([0108ab9](https://github.com/bordumb/dataing/commit/0108ab9b3a7db35b5d724537f8bd3a28ea706ce8))
* **core:** add BRANCH signal handling to orchestrator ([6ca9203](https://github.com/bordumb/dataing/commit/6ca9203cb1eb0945b8951b3491596e878529c430))
* **core:** add collaboration support with user branches ([9614be9](https://github.com/bordumb/dataing/commit/9614be9e9c0c079de796073f439ed75ac17cfa7b))
* **core:** add investigation domain entities ([53c45f4](https://github.com/bordumb/dataing/commit/53c45f4457efbf706d35bf42d498975add81ec35))
* **core:** add investigation repository protocol ([4637f61](https://github.com/bordumb/dataing/commit/4637f61ffcd4f1fc80ef6108e7c2525b6c2239c2))
* **core:** add investigation value objects ([36ba5a6](https://github.com/bordumb/dataing/commit/36ba5a6099a0b7fd7ad26f5e9761d3dc80a990da))
* **core:** add InvestigationOrchestrator with tick-based execution ([7e4db06](https://github.com/bordumb/dataing/commit/7e4db06e465f820f9b3e3d4e972c35770227bdcc))
* **core:** add lock acquisition and crash recovery to orchestrator ([f565e20](https://github.com/bordumb/dataing/commit/f565e20aedb4e05b5044235c7e911b8ab0270092))
* **core:** add PatternExtractionService for pattern learning ([70c9145](https://github.com/bordumb/dataing/commit/70c91452d050520917fb4657b3ffbe177d290d5f)), closes [hi#confidence](https://github.com/hi/issues/confidence)
* **core:** add step protocol and StepResult ([8437978](https://github.com/bordumb/dataing/commit/843797819576d66c663912c241c3749bedbf999b))
* **core:** add StepRegistry for step type to implementation mapping ([f9defc1](https://github.com/bordumb/dataing/commit/f9defc172fda36b1e6e6a9ff4537ff3c43b56a3e))
* **dataing:** add maestro type aliases and integration ([ae6f7b1](https://github.com/bordumb/dataing/commit/ae6f7b184035643ac718414218fba4bae8623dcd))
* **dataing:** add SchemaLookupAdapter implementing bond protocol ([9899aae](https://github.com/bordumb/dataing/commit/9899aaead45affa0981ee3ff3d1bd3902df0ffa2))
* **dataing:** migrate flow.py to new maestro Engine/Runner architecture ([917c0e6](https://github.com/bordumb/dataing/commit/917c0e60b09980df111879c3f246c455d047843c))
* **db:** add unified investigation architecture tables ([a2e308e](https://github.com/bordumb/dataing/commit/a2e308eddfa2ff976fe440249911efb08862d9fb))
* **demo:** add multi-user support with admin impersonation ([594f92b](https://github.com/bordumb/dataing/commit/594f92bca41c5a48754e3f663a5faba22b17d39e))
* **demo:** add second organization for multi-org demo ([53071da](https://github.com/bordumb/dataing/commit/53071da9231a38c251e4b8bb0a75763692a8da41))
* Durable Execution Engine (Epic fn-10) ([#58](https://github.com/bordumb/dataing/issues/58)) ([fb5b404](https://github.com/bordumb/dataing/commit/fb5b404100474586d3050748bf51f0afd0ccf1db))
* **entitlements:** add adapter factory with env-based selection ([d5cda3c](https://github.com/bordumb/dataing/commit/d5cda3ce773bf3ff45e3c09b8a98964e1cb39dd3))
* **entitlements:** add EntitlementsAdapter protocol ([c0ec7f4](https://github.com/bordumb/dataing/commit/c0ec7f447b7445897eea06fd2747907202eb030b))
* **entitlements:** add feature registry and plan definitions ([bc03053](https://github.com/bordumb/dataing/commit/bc03053b76663f5c694b26f36661619953d48b28))
* **entitlements:** add OpenCoreAdapter for free tier ([182f186](https://github.com/bordumb/dataing/commit/182f1863d9a8939e87df5935652555306aa0e4e2))
* **entitlements:** add require_feature and require_under_limit decorators ([0c95ef6](https://github.com/bordumb/dataing/commit/0c95ef600d0673f2f845b3dde660e3dc7d83b808))
* **feedback:** add feedback API client ([ef22b27](https://github.com/bordumb/dataing/commit/ef22b27653d1ecd22688017c9e95990c350b60cf))
* **feedback:** add feedback API schemas ([42765a3](https://github.com/bordumb/dataing/commit/42765a3ef548931ebd77e8874b2bb619d38f43f4))
* **feedback:** add feedback event repository methods to AppDatabase ([19c5915](https://github.com/bordumb/dataing/commit/19c5915844b170f9f013163a2a4e9ec2daa29ccf))
* **feedback:** add feedback_events table migration ([136caa3](https://github.com/bordumb/dataing/commit/136caa3412a571fe506e4ec108d03697d572ed5b))
* **feedback:** add FeedbackAdapter with emit() method ([92cdf8c](https://github.com/bordumb/dataing/commit/92cdf8c04a3df6911bf58e758ef8ca1991faeb21))
* **feedback:** add FeedbackButtons component with popover ([9f4cb82](https://github.com/bordumb/dataing/commit/9f4cb82758299b32e8cb1b46df4b42dea081cb3e))
* **feedback:** add FeedbackContext for state management ([c37d450](https://github.com/bordumb/dataing/commit/c37d450478b1a76c15423d0bcebe30eee2628107))
* **feedback:** add FeedbackEmitter protocol to core interfaces ([08f042b](https://github.com/bordumb/dataing/commit/08f042b6abdd45754d8ff44d7fb206580c828a9a))
* **feedback:** add FeedbackEvent type and EventType enum ([26859d8](https://github.com/bordumb/dataing/commit/26859d88da942ba0f216d3967188d8c105ae62cc))
* **feedback:** add GET /investigations/:id/feedback endpoint ([a9ae8b6](https://github.com/bordumb/dataing/commit/a9ae8b62bbdb2a18ce9670b388595d1249ea9f5f))
* **feedback:** add POST /feedback endpoint ([6277f9e](https://github.com/bordumb/dataing/commit/6277f9e370dc0597e980f56d98e25a2b860de8af))
* **feedback:** integrate feedback buttons into InvestigationDetail ([ca69764](https://github.com/bordumb/dataing/commit/ca697649f988249269f75d3af66149c104abf671))
* **feedback:** wire FeedbackAdapter into orchestrator ([35e80da](https://github.com/bordumb/dataing/commit/35e80da0b40e2f2f3887c1697cbcd8900d5bd47d))
* **flow:** wire investigation workflow with maestro engine ([11fb8f3](https://github.com/bordumb/dataing/commit/11fb8f3537d97ad59509857e370618f587040b16))
* **fn-5:** complete maestro extraction - final cleanup and docs ([3be6c2b](https://github.com/bordumb/dataing/commit/3be6c2bb84996ff5ec87eaf56089ae253165fc8a))
* **frontend:** add demo toggle for testing entitlements UI ([a75df92](https://github.com/bordumb/dataing/commit/a75df9253fba64a57b0b975fc15cdac8bd9a5a95))
* **frontend:** add entitlements context and useEntitlements hook ([736ce69](https://github.com/bordumb/dataing/commit/736ce69af3f8e5327ba163513586adc236036d2e))
* **frontend:** add JWT auth types, API, and context ([f2d9d23](https://github.com/bordumb/dataing/commit/f2d9d23f4851aa4d35d006462fd628ba7ed37adb))
* **frontend:** add JWT login page with email/password auth ([6d86b21](https://github.com/bordumb/dataing/commit/6d86b2133ae35c733a91de64757f5b0516b83579))
* **githunter:** add GitHub API integration for PR lookup and author enrichment ([0f45a98](https://github.com/bordumb/dataing/commit/0f45a98f613d3eea287e48a3df355392abdaa500))
* **githunter:** add types and protocol definitions ([904ff4c](https://github.com/bordumb/dataing/commit/904ff4ce3a8017adbfdb7ed233c89f81c1bfa10e))
* **githunter:** implement blame_line with async git subprocess ([5548d52](https://github.com/bordumb/dataing/commit/5548d5237de05a340ae7038193cd526c9165f3fa))
* **githunter:** implement get_expert_for_file for code ownership analysis ([e9efa01](https://github.com/bordumb/dataing/commit/e9efa01541447fecaab8114c7d9bdadeb07f32c8))
* implement Bond agent framework ([c1e1230](https://github.com/bordumb/dataing/commit/c1e12304a158d7adec72535913358c1bfb11c76c))
* **issues:** add comments and watchers API endpoints ([c0165d8](https://github.com/bordumb/dataing/commit/c0165d84467da98e13177b00a7708287e4404923))
* **issues:** add CRUD API endpoints with state machine ([9ca7c98](https://github.com/bordumb/dataing/commit/9ca7c98afc70db32046903442da05a0dbc42015b))
* **issues:** add database migration and SQLAlchemy models ([bd25e4b](https://github.com/bordumb/dataing/commit/bd25e4bb369688f2c0fe1a025d47f34019f01670))
* **issues:** add dataset picker, date picker, and column name to IssueCreate ([fa621a2](https://github.com/bordumb/dataing/commit/fa621a284578aa59dec0aca707c87308dfd63952))
* **issues:** add events timeline and SSE streaming endpoints ([26335ab](https://github.com/bordumb/dataing/commit/26335ab606dfbea1451a7e5976a3fef1dcdf552a))
* **issues:** add integration webhooks infrastructure ([5e596f4](https://github.com/bordumb/dataing/commit/5e596f4b66698e72c4b5fb0f450c13c7fc6414c1))
* **issues:** add investigation spawn API endpoints ([cb701d8](https://github.com/bordumb/dataing/commit/cb701d88e36caee3e5766e8a5dc624122d88e7c0))
* **issues:** add IssueCreate and IssueWorkspace frontend pages ([c9d6018](https://github.com/bordumb/dataing/commit/c9d601896d51579f976224da5284c0f731dc0ca5))
* **issues:** add IssueList frontend page ([4b4e37e](https://github.com/bordumb/dataing/commit/4b4e37ef9f164d6541e1a7c88fcaeb67f06caf64))
* **issues:** add Jira and external provider webhook adapters ([92b16e5](https://github.com/bordumb/dataing/commit/92b16e5209024e665d862823f4710323c08bb7b6))
* **issues:** add SLA tracking and breach notifications ([6962bc0](https://github.com/bordumb/dataing/commit/6962bc052cdb96869d01cba3cb8bac05baed2bd1))
* **landing:** add 4 rows of properly aligned logo icons ([851fa8a](https://github.com/bordumb/dataing/commit/851fa8a7a74e7158df535969e6ac25fcbfa781d1))
* **landing:** add labels and improve centering for hero animation ([8ff3862](https://github.com/bordumb/dataing/commit/8ff3862fb7103112492f3612b34d065c260604db))
* **landing:** combine Airflow, dbt, and OpenLineage into lineage icon ([027b2d3](https://github.com/bordumb/dataing/commit/027b2d3602677eacb20f09959d710ba977df8b23))
* **landing:** redesign hero icons with refined aesthetic ([1457237](https://github.com/bordumb/dataing/commit/145723746b72d1fc3edd54e6888143e153aae1f9))
* **landing:** replace circles with Airflow, GitHub, and anomaly icons ([3b542e4](https://github.com/bordumb/dataing/commit/3b542e4b8a5405b2e036da250402d43313910928))
* LLM output quality validation with discrimination scoring ([#26](https://github.com/bordumb/dataing/issues/26)) ([ee6184d](https://github.com/bordumb/dataing/commit/ee6184d4cd6810ff02c2c09f425fb0de73b08753))
* **maestro:** add await_token and context_update to StepResult ([3748dac](https://github.com/bordumb/dataing/commit/3748dac9c251eb64dd413b9332e7e9e8432b3542))
* **maestro:** add commands.py with Command types ([59da620](https://github.com/bordumb/dataing/commit/59da620b91df0cab8989183426398198a9229564))
* **maestro:** add core protocols for generic workflow engine ([5248724](https://github.com/bordumb/dataing/commit/5248724cea56770944adb4870d83e260fb0b049e))
* **maestro:** add determinism and replay tests for event-sourced architecture ([bc602cd](https://github.com/bordumb/dataing/commit/bc602cdfc44f34faf707ae24931aedad74744129))
* **maestro:** add engine.py with pure reducer Engine class ([6da2410](https://github.com/bordumb/dataing/commit/6da241053343dbf75c434f36fad617cec7f411cf))
* **maestro:** add events.py with complete event catalog ([df36d40](https://github.com/bordumb/dataing/commit/df36d40d53e6bec2367029d815841ef6671463c2))
* **maestro:** add log.py with EventLog protocol and InMemoryEventLog ([24935bc](https://github.com/bordumb/dataing/commit/24935bc0933b706bcd3db07e3301d558983bf4f3))
* **maestro:** add merge.py with MergeStrategy protocol ([82a5b1d](https://github.com/bordumb/dataing/commit/82a5b1d12c33b4832c3ea134a3bbf7320191258b))
* **maestro:** add pluggable signal handler system ([2a3164e](https://github.com/bordumb/dataing/commit/2a3164eab2fee32ecb4ac8b5380ea2ef9cc65c1b))
* **maestro:** add replay.py with Replayer class ([306e1f7](https://github.com/bordumb/dataing/commit/306e1f79b576a6fad8bee58c50e4c2b214f9950b))
* **maestro:** add runner.py with async Runner class ([da7b7bf](https://github.com/bordumb/dataing/commit/da7b7bfaebebf236953bb75126788124e714c918))
* **maestro:** add state.py with RunState, BranchState, AwaitState ([bec1d6a](https://github.com/bordumb/dataing/commit/bec1d6a0bd0c718374004177e9236e902ce82df3))
* **maestro:** implement Workflow engine with tick loop ([934f0ef](https://github.com/bordumb/dataing/commit/934f0ef5fc592c51bf2554eefaf32ebf28d4cc59))
* **maestro:** refactor workflow.py as facade over Engine+Runner ([99dde83](https://github.com/bordumb/dataing/commit/99dde8367a609fa9fe021fc42f26a0c18d99389a))
* **maestro:** update __init__.py exports with new event-sourced architecture ([ba66e6d](https://github.com/bordumb/dataing/commit/ba66e6da9bcff4c886eeecf64702f3c07fbfb8c7))
* **notifications:** add backend notifications table and REST API ([4e53991](https://github.com/bordumb/dataing/commit/4e53991fe7ad3f2884e4c07d3a71ea1c954cc504))
* **notifications:** add interactive cards with optimistic updates ([e544049](https://github.com/bordumb/dataing/commit/e54404900fa81a0588a4bde782cedbc6d1d0d918))
* **notifications:** add NotificationProvider and sidebar badge ([5739fa4](https://github.com/bordumb/dataing/commit/5739fa4c7ea4dbd9b6af85bc4627fdc42d33e94a))
* **notifications:** add SSE endpoint and investigation completion notifications ([23252d5](https://github.com/bordumb/dataing/commit/23252d594592d1c1b6c779225a815931ce658f5a))
* Observability & SLOs with OpenTelemetry (Epic fn-12) ([#62](https://github.com/bordumb/dataing/issues/62)) ([d2eb7ec](https://github.com/bordumb/dataing/commit/d2eb7ec2474642012b7496739b3fb2e81f980e90))
* persist and display feedback reason/comment after reload ([b871203](https://github.com/bordumb/dataing/commit/b871203ada7e4768ff63b82e44d06af0a7767639))
* refactor AnthropicClient to use Pydantic AI agents ([7339c0e](https://github.com/bordumb/dataing/commit/7339c0ee870ebb3fa20dec31702af37662c71b0f))
* register RBAC and SSO/SCIM routes in API router ([39973aa](https://github.com/bordumb/dataing/commit/39973aa8589570ff7e20bac436dd1d391502e0a0))
* reorganize codebase into CE/EE open-core structure ([f6bbe97](https://github.com/bordumb/dataing/commit/f6bbe978bf5638aafa85c223cb4b8526fd8784ec))
* restructure navigation with Admin page and role-based visibility ([c5c1924](https://github.com/bordumb/dataing/commit/c5c192438f334094efabff5a7040cafd8c24a2a6))
* restructure to monorepo with Astro landing site ([a988394](https://github.com/bordumb/dataing/commit/a988394b65e8a60b9101f35bec34b9895cbe2219))
* **runbooks:** add runbook model and knowledge base APIs (fn-14.12) ([557bbd6](https://github.com/bordumb/dataing/commit/557bbd6d8e324d0f6928bb157acad71c5f203b4e))
* **safety:** replace regex SQL validation with sqlglot AST parsing ([#56](https://github.com/bordumb/dataing/issues/56)) ([5491b90](https://github.com/bordumb/dataing/commit/5491b900491af765ee52e9ac58e4336db07c0949))
* **scim:** add SCIM 2.0 schemas ([ff231b4](https://github.com/bordumb/dataing/commit/ff231b4c409c67bd2cc97febf31c66b96a56c22f))
* **scim:** add SCIM token repository ([1296663](https://github.com/bordumb/dataing/commit/12966639823bc78a897d276adb2810138a5a604a))
* show support badge on closed hypothesis accordion ([aea981e](https://github.com/bordumb/dataing/commit/aea981e106a71f2b14797ae51a61a759b9f15a2d))
* **sso:** add DNS verification service for domain claims ([9daf2d3](https://github.com/bordumb/dataing/commit/9daf2d3ca8467114ff404750a2b1fe5854098212))
* **sso:** add domain claim and verification routes (fn-6.8) ([9ec166f](https://github.com/bordumb/dataing/commit/9ec166f2f98ca3f26597a3260d73cbf78474e7ab))
* **sso:** add email verification for account linking (fn-6.6) ([85c802e](https://github.com/bordumb/dataing/commit/85c802e03f75e8571026435f842dde7f85820c0f))
* **sso:** add OIDC authentication provider ([9de31d5](https://github.com/bordumb/dataing/commit/9de31d5ee6f6fbc2ee370d292a092e725af09b18))
* **sso:** add security foundation for SSO implementation (fn-6.1, fn-6.2, fn-6.3) ([e2c89a3](https://github.com/bordumb/dataing/commit/e2c89a3136fac21f5f2cb2a98c10abfd170e5470))
* **sso:** add SSO admin configuration routes (fn-6.7) ([3ad6896](https://github.com/bordumb/dataing/commit/3ad68963a5c6c26944fab56d38e51b164e9120cc))
* **sso:** add SSO and SCIM database tables ([375af78](https://github.com/bordumb/dataing/commit/375af780f7975b25b25f2c6ccf183f132d4fcd68))
* **sso:** add SSO discovery endpoint ([75e2165](https://github.com/bordumb/dataing/commit/75e2165effa3bc875789b3c3a9c16ffb105b3ddc))
* **sso:** add SSO domain types ([6ecce72](https://github.com/bordumb/dataing/commit/6ecce722555974b75b41c49d9f7df9949d9073f4))
* **sso:** add SSO integration tests (fn-6.9) ([946d515](https://github.com/bordumb/dataing/commit/946d515d2cbbbf6134be5f90f6e26ddf1876519c))
* **sso:** add SSO repository adapter ([a4a04fc](https://github.com/bordumb/dataing/commit/a4a04fc8812518fe8fd6489d3a9b93dbd316d170))
* **sso:** implement SSO callback with JIT user provisioning (fn-6.5) ([e153c59](https://github.com/bordumb/dataing/commit/e153c591451d73205b45276e21ee93d47bd67758))
* **sso:** wire SSO discovery endpoint with database lookup (fn-6.4) ([c933d27](https://github.com/bordumb/dataing/commit/c933d271efbd84ff2988a7796a3097b09a466d56))
* **steps:** add CheckPatternsStep for root cause pattern matching ([a372c83](https://github.com/bordumb/dataing/commit/a372c83d8d92cad8f44b3065d8d5b29ec5425452)), closes [Hi#confidence](https://github.com/Hi/issues/confidence)
* **steps:** add ExecuteQueryStep for running SQL queries ([643597e](https://github.com/bordumb/dataing/commit/643597e838cc59bc01ead21cc5db2d6869b3d839))
* **steps:** add GatherContextStep ([baf085c](https://github.com/bordumb/dataing/commit/baf085ce7b95c6d6cf040216eecd2bf7a687b9a5))
* **steps:** add GenerateHypothesesStep ([9d5ea99](https://github.com/bordumb/dataing/commit/9d5ea9910827afa0b5b9bfd7ed67c2824de8e25d))
* **steps:** add GenerateQueryStep for hypothesis testing ([f1afe78](https://github.com/bordumb/dataing/commit/f1afe78b6546d20ff352dab2688f080edcfab1db))
* **steps:** add InterpretEvidenceStep for evidence interpretation ([ab56878](https://github.com/bordumb/dataing/commit/ab56878a9cfd8b3a9ff51da5657cf54da2e3815d))
* **steps:** add SynthesizeStep for root cause analysis ([802644f](https://github.com/bordumb/dataing/commit/802644fb04fec673a51a93537a7b430637ec4ff8))
* **steps:** port investigation steps to maestro protocol ([9eb0f4a](https://github.com/bordumb/dataing/commit/9eb0f4a317dfbc00c89a68998a6f30c260fb8857))
* support multiple datasets in investigations ([1fd2ee5](https://github.com/bordumb/dataing/commit/1fd2ee5ae416f3adfbe2f037c9fb42ee380c742c))
* **temporal:** add 8 activity factory functions for fn-16.4 ([ba77347](https://github.com/bordumb/dataing/commit/ba77347b599d920e3f8d3d172f769b72537f64e2))
* **temporal:** add crash recovery test script for fn-16.3 ([8813e6b](https://github.com/bordumb/dataing/commit/8813e6b8a414ec81ba48ba929f3b53d024b0a988))
* **temporal:** add InvestigationWorkflow POC with 3 activities for fn-16.2 ([179f2c5](https://github.com/bordumb/dataing/commit/179f2c59f910fe1c2bfe35b31f2c20f53356ab8b))
* **temporal:** add Queries for investigation status for fn-16.7 ([197d443](https://github.com/bordumb/dataing/commit/197d443a81d3dd6da6da52e02cdef1253bfba565))
* **temporal:** add Signals for cancellation and AWAIT_USER for fn-16.6 ([24573c8](https://github.com/bordumb/dataing/commit/24573c8e86f32b62ff55ab381afd174dbd9cbbde))
* **temporal:** add Temporal SDK and configuration for fn-16.1 ([885cb1c](https://github.com/bordumb/dataing/commit/885cb1cf0efb712ff27ab82e5fa95ff4a33b0459))
* **temporal:** create Temporal worker entrypoint for fn-16.8 ([246ea32](https://github.com/bordumb/dataing/commit/246ea32a88cbaa8fb70179241c93344e4e12c19d))
* **temporal:** implement EvaluateHypothesisWorkflow child workflow for fn-16.5 ([f193553](https://github.com/bordumb/dataing/commit/f1935538f99bc7aa4b77a7c15cc48b41d852e86f))
* **temporal:** wire API routes to TemporalInvestigationClient for fn-16.9 ([8b971b7](https://github.com/bordumb/dataing/commit/8b971b70392abf1e261bb554f7b69673b53ca533))
* **ui:** add Popover component ([2a567a8](https://github.com/bordumb/dataing/commit/2a567a83d1c9c1798ef525b50db1d1933ce2c7cb))
* **usage:** add live usage metrics dashboard ([1cd23db](https://github.com/bordumb/dataing/commit/1cd23db87a928c689f17e356f9691b59e3790b2c))
* **usage:** wire UsageTracker into investigation flow ([30a2522](https://github.com/bordumb/dataing/commit/30a2522f5e8bbabec2f888854851442a7de7cf73))
* wire up JWT auth in frontend and add demo seed data ([99eb98e](https://github.com/bordumb/dataing/commit/99eb98edcde7db21d296d4b3fb667b9d1f963d34))
