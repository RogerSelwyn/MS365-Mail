# Changelog

## v1.16.1 (2026/12/12)
### 🐛 Fixes
- [Move has_attachments retrieval outside the event loop](https://github.com/RogerSelwyn/MS365-Mail/commit/294668af7f2d1d706734cc577fb7b149c64be8a3) - @RogerSelwyn

### 🧰 Maintenance
- [Improved code for extensibility](https://github.com/RogerSelwyn/MS365-Mail/commit/0ef43488bcef321e7a3f23b5e6f6d5184fcbae21) - @RogerSelwyn

### 🔖 Release
- [Release v1.16.1](https://github.com/RogerSelwyn/MS365-Mail/commit/6defb444f77334565c8415489183338e1b631229) - @RogerSelwyn




## v1.16.0 (2026/12/11)
### ✨ Enhancements
- [Add public client auth method](https://github.com/RogerSelwyn/MS365-Mail/commit/6ccfe6ff57d534f5c643e2887ea6f6b0f62a90cb) - @RogerSelwyn

### 🐛 Fixes
- [Ensure BS4 is outside the event loop](https://github.com/RogerSelwyn/MS365-Mail/commit/3cbe7ea113a9591e732d105b418f47038f283ea9) - @RogerSelwyn
- [Cache has_attachments result to reduce BS4 usage](https://github.com/RogerSelwyn/MS365-Mail/commit/a77f1dee91d602484e778a560e07ddce80b53266) - @RogerSelwyn

### 🧰 Maintenance
- [Add connectivity method](https://github.com/RogerSelwyn/MS365-Mail/commit/922cb5613cd6b752eb9aed83d89da833e3277ad9) - @RogerSelwyn
- [Add further support for personal account checking](https://github.com/RogerSelwyn/MS365-Mail/commit/295f2f0d39d7772c48b1fbbda53f3500b25de72d) - @RogerSelwyn

### ⬆️ Dependencies
- [update github/codeql-action action to v4.39.6 (#118)](https://github.com/RogerSelwyn/MS365-Mail/commit/fda39cb88874daba3c7b85e250179c311f589cd6) - @renovate[bot]
- [update dependency ruff to v0.17.7 (#119)](https://github.com/RogerSelwyn/MS365-Mail/commit/ab91f5eb2d4035a54ad6c10ff8df18fa7f79dd63) - @renovate[bot]

### 📚 Documentation
- [Exclude install instructions from marketplace readme](https://github.com/RogerSelwyn/MS365-Mail/commit/36710abb1078358499ff3224f8514f0bfb6ee230) - @RogerSelwyn

### 🔖 Release
- [Release v1.16.0](https://github.com/RogerSelwyn/MS365-Mail/commit/4b2135b45944683096cd3c4d5e00249f85512640) - @RogerSelwyn





## v1.15.4 (2026/12/06)
### 🐛 Fixes
- [Only parse the HTML of new or changed emails](https://github.com/RogerSelwyn/MS365-Mail/pull/115) - @amiel-35

### 🧰 Maintenance
- [Move autoreply parsing outside the event loop and cache](https://github.com/RogerSelwyn/MS365-Mail/commit/81ab06377b1546750aca60fdd13c964bf155563b) - @RogerSelwyn
- [Sourcery code recommendation](https://github.com/RogerSelwyn/MS365-Mail/commit/1c7fa4fd3953eacbb8b43fb219ce93c7464eb455) - @RogerSelwyn

### ⬆️ Dependencies
- [update github/codeql-action action to v4.39.4 (#109)](https://github.com/RogerSelwyn/MS365-Mail/commit/23953418949c1a49fc2b02f6e65e8b6da99cafb9) - @renovate[bot]
- [update astral-sh/setup-uv action to v10.4.0 (#110)](https://github.com/RogerSelwyn/MS365-Mail/commit/eb0475e9906e691d238b4bc7e673ff51b457f788) - @renovate[bot]
- [update github/codeql-action action to v4.39.5 (#113)](https://github.com/RogerSelwyn/MS365-Mail/commit/708455fb3b723eb867abb684b383486fdae1e2b2) - @renovate[bot]
- [update astral-sh/setup-uv action to v10.4.1 (#116)](https://github.com/RogerSelwyn/MS365-Mail/commit/bf51244da69afa7b2aff54415f5b3001e87138bf) - @renovate[bot]
- [update astral-sh/setup-uv action to v10.4.2 (#117)](https://github.com/RogerSelwyn/MS365-Mail/commit/313177d1afbc84cb6a1a128e69fdfac090ac9948) - @renovate[bot]

### ✅ Test
- [Bring tests back inline with base](https://github.com/RogerSelwyn/MS365-Mail/commit/300263854e17cb37c2e06d3cf1c48a61423b3513) - @RogerSelwyn

### 🔖 Release
- [Release v1.15.4](https://github.com/RogerSelwyn/MS365-Mail/commit/ce36da013a304caf7fa768a86927f29eaf1dbbff) - @RogerSelwyn


## v1.15.3 (2026/11/20)
### 🐛 Fixes
- [Fix unique id migration for all entities](https://github.com/RogerSelwyn/MS365-Mail/commit/f14058e6a054b507a80736b8cf368b6bbdc7de1b) - @RogerSelwyn

### ⬆️ Dependencies
- [update dependency ruff to v0.17.6 (#108)](https://github.com/RogerSelwyn/MS365-Mail/commit/5abb5dd48ec53f350b4c2ea87db0706e22b4348d) - @renovate[bot]

### 🔖 Release
- [Release v1.15.3](https://github.com/RogerSelwyn/MS365-Mail/commit/ca81bf346cdcb233f6222277123d6133b8744ca1) - @RogerSelwyn




## v1.15.2 (2026/11/19)
### 🐛 Fixes
- [Fix unique_id naming on migration from 2.0](https://github.com/RogerSelwyn/MS365-Mail/commit/54f5e687ab5c3a51a6eccb0c1255ae4a686918e1) - @RogerSelwyn

### 🧰 Maintenance
- [Minor code tidy up](https://github.com/RogerSelwyn/MS365-Mail/commit/4cc2a468d2f053393c26a30837e0d5792526fea0) - @RogerSelwyn
- [Split email and autoreply coordinators](https://github.com/RogerSelwyn/MS365-Mail/commit/7ed19e4379ab0dcefabd7efcf01c47f3c4e8c59a) - @RogerSelwyn
- [Sourcery code recommendation](https://github.com/RogerSelwyn/MS365-Mail/commit/5a0c0d693d7c3e4b6b97765bdd030be7307bb5c1) - @RogerSelwyn
- [Update workflows](https://github.com/RogerSelwyn/MS365-Mail/commit/561cc6714ae878e27f82a0d46a093c542ad3769c) - @RogerSelwyn
- [Sourcery recommendations](https://github.com/RogerSelwyn/MS365-Mail/commit/53280449a1b3c11ded5785a03a26085bb21f7fa0) - @RogerSelwyn
- [Use central renovate config](https://github.com/RogerSelwyn/MS365-Mail/commit/6f2bd79ff1a582843c1adc31b991077bc6d82b7a) - @RogerSelwyn

### ⬆️ Dependencies
- [update dependency ruff to v0.17.5 (#107)](https://github.com/RogerSelwyn/MS365-Mail/commit/fcb9a5399794c09f476b41a29cb82b5daa661567) - @renovate[bot]

### 🔖 Release
- [Release 1.15.2](https://github.com/RogerSelwyn/MS365-Mail/commit/a6275626f7256c7522bfbbf9898d17c50bee48a2) - @RogerSelwyn




## v1.15.1 (2026/11/12)
### 🐛 Fixes
- [Ensure entities aren't duplicated on folder change](https://github.com/RogerSelwyn/MS365-Mail/commit/92e3d66f2390887c21a513eaf4da5e52673c06c4) - @RogerSelwyn

### 🧰 Maintenance
- [Replace voluptuous with probatio](https://github.com/RogerSelwyn/MS365-Mail/commit/084729eff401ae591b6c0ef2c9f1fa021c72344d) - @RogerSelwyn
- [Add renovate.json](https://github.com/RogerSelwyn/MS365-Mail/commit/915be5fdef19ad830148a82303bd685b19eb7afb) - @renovate[bot]
- [Configure Renovate and remove Dependabot](https://github.com/RogerSelwyn/MS365-Mail/commit/effa245ee9978272fd7f0f397d8a5adbc7b2dbf1) - @RogerSelwyn
- [Add support for personal account identification](https://github.com/RogerSelwyn/MS365-Mail/commit/e10c8e7b998b27b9e74efb003f30bffea802bd5f) - @RogerSelwyn
- [Correct minor typo](https://github.com/RogerSelwyn/MS365-Mail/commit/f97a164b0d058491bff9d14a976e112c9af69063) - @RogerSelwyn

### ⬆️ Dependencies
- [update astral-sh/setup-uv action to v10.3.3](https://github.com/RogerSelwyn/MS365-Mail/commit/f78b0cd45ec1cdbd2d2b7546770b6c8e7b5914bd) - @renovate[bot]
- [update github/codeql-action action to v4.39.3](https://github.com/RogerSelwyn/MS365-Mail/commit/8c075078e0f5fbd296491e001ceaa56479ddf355) - @renovate[bot]
- [update dependency ruff to v0.17.4](https://github.com/RogerSelwyn/MS365-Mail/commit/e21a167466645b8ec6ba49d7529cba6e747c9097) - @renovate[bot]
- [update dependency python to 3.15](https://github.com/RogerSelwyn/MS365-Mail/commit/b0e62ae09af005212502cdca62a475dd4d2240af) - @renovate[bot]

### ✅ Test
- [Change test HA to 2026.11.0](https://github.com/RogerSelwyn/MS365-Mail/commit/a096aecd2a2304a00126b4e9093d7f64b94abee8) - @RogerSelwyn
- [Add testing support for personal accounts](https://github.com/RogerSelwyn/MS365-Mail/commit/bfd9eaba0e029a425c9e5d1ad3aa5d4fc5ce1a7f) - @RogerSelwyn
- [Update testing requirements](https://github.com/RogerSelwyn/MS365-Mail/commit/280cb086a4b721526847210da6ab08d73724ebc8) - @RogerSelwyn

### 🔖 Release
- [Release v1.15.1](https://github.com/RogerSelwyn/MS365-Mail/commit/959ed3758d6649403d8c31d80f9208950d1b93ef) - @RogerSelwyn



## v1.15.0 (2026/11/08)
### ✨ Enhancements
- [Add config subentry support](https://github.com/RogerSelwyn/MS365-Mail/commit/1402c40302ab771802959384f5f61193debdee78) - @RogerSelwyn

### 🐛 Fixes
- [Fix duplication of entries at migration to 2.1 config](https://github.com/RogerSelwyn/MS365-Mail/commit/a1d9ddeaec5507f643912aaf04f5f31b1389bf68) - @RogerSelwyn

### 🧰 Maintenance
- [Remove linting error](https://github.com/RogerSelwyn/MS365-Mail/commit/a6eff078ced360efcd2c2c26418cc7f4f71f7969) - @RogerSelwyn

### 📚 Documentation
- [Add docs for subentry](https://github.com/RogerSelwyn/MS365-Mail/commit/4f21ceae9cadd50dfc690bff11e6489a4f43557d) - @RogerSelwyn

### 🔖 Release
- [Release v1.15.0](https://github.com/RogerSelwyn/MS365-Mail/commit/c806de2beecdb83a9e704a1696b09a7dea59c055) - @RogerSelwyn

### Other
- [Update README.md with Marketplace badge](https://github.com/RogerSelwyn/MS365-Mail/commit/5f4891bc9366c69152f979162eab1d9418a06538) - @RogerSelwyn


## v1.14.0 (2026/11/05)
### ✨ Enhancements
- [Add External Secret support](https://github.com/RogerSelwyn/MS365-Mail/commit/a2b9d326c6605acc38ac6dad1503bf3374548128) - @RogerSelwyn

### 🧰 Maintenance
- [Remove dependencies that exist in HA Core](https://github.com/RogerSelwyn/MS365-Mail/commit/d91051c5260679b747ade0850557091e5b5af18d) - @RogerSelwyn
- [Add categories and bump HA core to 2026.11.0](https://github.com/RogerSelwyn/MS365-Mail/commit/b164789ec14eb4640c2ae4d606caebf89de9aa03) - @RogerSelwyn
- [Remove redundant delete_issues](https://github.com/RogerSelwyn/MS365-Mail/commit/da9bdfa71f777cf7188048bf8cbf5efac7dd7a27) - @RogerSelwyn
- [Config entry methods now return None](https://github.com/RogerSelwyn/MS365-Mail/commit/dfa0405ea84c76731a40ee0fd1c850deb1d5095d) - @RogerSelwyn
- [Config entry unload methods should return None](https://github.com/RogerSelwyn/MS365-Mail/commit/37dace2388bd6400e12bd9453232996e4fcc9453) - @RogerSelwyn
- [Config entry unload methods should return None](https://github.com/RogerSelwyn/MS365-Mail/commit/ab2a2215642b5fd2931cd6b4c257da38e85dd7f9) - @RogerSelwyn

### ⬆️ Dependencies
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/79060ad2703d8c774c0457ee0d2156e6ebd36add) - @actions-user
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/8945b55fe4ab935b49f061af2c499e7f8b74d89f) - @actions-user

### ✅ Test
- [Migrate to pytest_homeassistant](https://github.com/RogerSelwyn/MS365-Mail/commit/2912781c43f5dba009a693f62d0aa4ffb31ca40f) - @RogerSelwyn
- [Tweak tests to stop files being left behind](https://github.com/RogerSelwyn/MS365-Mail/commit/96a9003382a6a5872aa4db9f50e5060658a4c976) - @RogerSelwyn
- [Update testing for completeness](https://github.com/RogerSelwyn/MS365-Mail/commit/58de1e0cdbd1a621c121eb8c3497a27760c171a8) - @RogerSelwyn
- [Minor tweak](https://github.com/RogerSelwyn/MS365-Mail/commit/56dae3072d6cdb890c9de07f13f8a1d8991dce0f) - @RogerSelwyn
- [Update test exclusions](https://github.com/RogerSelwyn/MS365-Mail/commit/9565138458c7a3124cb43b60f81cd1a988f02b00) - @RogerSelwyn
- [Add environment secret default to tests](https://github.com/RogerSelwyn/MS365-Mail/commit/9bc138ff40c18b8f49595da6108b7fcc244b59a2) - @RogerSelwyn

### Other
- [Revert "maint: Remove dependencies that exist in HA Core"](https://github.com/RogerSelwyn/MS365-Mail/commit/a3e1231c86bdf774284bad20060be6c3ebb68ee9) - @RogerSelwyn




## v1.13.3 (2026/10/29)
### 🐛 Fixes
- [Show reconfigure succesful transalation](https://github.com/RogerSelwyn/MS365-Mail/commit/fd442c4da943c269269b1d84764106d7e60500d6) - @RogerSelwyn
- [Apply fixes from calendar base changes](https://github.com/RogerSelwyn/MS365-Mail/commit/0c20d7068945396f2f68874ec6e7235f00b29410) - @RogerSelwyn

### 🧰 Maintenance
- [Remove double reload after config change](https://github.com/RogerSelwyn/MS365-Mail/commit/aa8f460c9f2da618db8bdfd7cc36167c77b677c6) - @RogerSelwyn
- [Update to HA Ruff standards](https://github.com/RogerSelwyn/MS365-Mail/commit/70e12cc0fff51b7a7e9db9186e66d76bd0b10c42) - @RogerSelwyn
- [Minor ruff tweaks](https://github.com/RogerSelwyn/MS365-Mail/commit/ab8fdeab86c6d432f7cd754839d09edb1cbcacc9) - @RogerSelwyn
- [Sync uv.lock](https://github.com/RogerSelwyn/MS365-Mail/commit/b47dbeab738c4ce70f8c789de98f66dd954b4d6f) - @RogerSelwyn
- [Ruff format change](https://github.com/RogerSelwyn/MS365-Mail/commit/d814185352cbb2cee58e8baee3cb0bbb7964eac7) - @RogerSelwyn
- [Remove deprecated attribute](https://github.com/RogerSelwyn/MS365-Mail/commit/bf6656dcd5f31fbb3eaf40b029d1ad4b4197ac33) - @RogerSelwyn

### ⬆️ Dependencies
- [bump actions/setup-python from 6 to 7](https://github.com/RogerSelwyn/MS365-Mail/commit/4440f7991b783e7448b1d647783a486b65416cbb) - @dependabot[bot]
- [bump actions/stale from 10 to 11](https://github.com/RogerSelwyn/MS365-Mail/commit/6da5ca1d83fb14b25d8b0bbee741d416ecb1f16f) - @dependabot[bot]
- [bump github/codeql-action from 4 to 4.37.4](https://github.com/RogerSelwyn/MS365-Mail/commit/aaaf0ee5e3a32a0396147c86c2f99d59a9f9b18b) - @dependabot[bot]
- [bump astral-sh/setup-uv from 8.1.0 to 10.0.1](https://github.com/RogerSelwyn/MS365-Mail/commit/f125511aa607dc66a02e36a68baceb0b59286292) - @dependabot[bot]
- [update pygithub requirement from >=2.9.1 to >=2.10.0](https://github.com/RogerSelwyn/MS365-Mail/commit/0d0ed7adec0bbd9b5d71b179a6d381e9af463dd6) - @dependabot[bot]
- [bump github/codeql-action from 4.37.4 to 4.38.2](https://github.com/RogerSelwyn/MS365-Mail/commit/49b8963f677ad0320880d5f168efa6ccf41bce14) - @dependabot[bot]
- [bump astral-sh/setup-uv from 10.0.1 to 10.2.0](https://github.com/RogerSelwyn/MS365-Mail/commit/7188928a0286fdfeecacc1a4a4564d8a23470277) - @dependabot[bot]
- [update pytest-homeassistant-custom-component requirement](https://github.com/RogerSelwyn/MS365-Mail/commit/30bf82699323183c18caa2f4ae196f30b1d4e0df) - @dependabot[bot]
- [bump github/codeql-action from 4.38.2 to 4.39.1](https://github.com/RogerSelwyn/MS365-Mail/commit/a6f83e1e81558723a2b1deb6c11929b252668ec2) - @dependabot[bot]
- [bump astral-sh/setup-uv from 10.2.0 to 10.3.2](https://github.com/RogerSelwyn/MS365-Mail/commit/d09c0241087ec89283b7f87e1e45f6038a67ef84) - @dependabot[bot]
- [update pytest-homeassistant-custom-component requirement](https://github.com/RogerSelwyn/MS365-Mail/commit/635fbd4366a93ce9b593a5189a4c5f2b00eb574c) - @dependabot[bot]
- [Bump HA Core to 2025.6.0](https://github.com/RogerSelwyn/MS365-Mail/commit/f671ff3578dbd485b2f1c7e9d4385b31e4ade63c) - @RogerSelwyn

### 📚 Documentation
- [Tidy up changelog](https://github.com/RogerSelwyn/MS365-Mail/commit/fd5c2e9416cda92f135331ea37ffd0c4b9c0e04f) - @RogerSelwyn

### ✅ Test
- [Format tests with Ruff](https://github.com/RogerSelwyn/MS365-Mail/commit/4bf0f233c007b99f212974973009fd72eb009e32) - @RogerSelwyn

### 🔖 Release
- [Release v1.13.3](https://github.com/RogerSelwyn/MS365-Mail/commit/767a8e6ff5eeca58425f762e3033132fc19c02d4) - @RogerSelwyn

### Other
- [Update ruff version to 0.16.3](https://github.com/RogerSelwyn/MS365-Mail/commit/8d17be2a38bb1f140f9ad20670ac20ab71418d52) - @RogerSelwyn




## v1.13.2 (2026/07/13)
### 🐛 Fixes
- [Reinstate async_update_reload_and_abort to reload on reconfigure](https://github.com/RogerSelwyn/MS365-Mail/commit/f4e387592a1184e88a9aba5558a983ee8d6030eb) - @RogerSelwyn

### ⬆️ Dependencies
- [update pytest-homeassistant-custom-component requirement](https://github.com/RogerSelwyn/MS365-Mail/commit/3ece15edfab5a976c76c55c982c573def06bf52a) - @dependabot[bot]
- [Add versioning strategy to Dependabot config](https://github.com/RogerSelwyn/MS365-Mail/commit/668ee6290722d629c50f8ac78fada710c471dd60) - @RogerSelwyn

### 🔖 Release
- [Release v1.13.2](https://github.com/RogerSelwyn/MS365-Mail/commit/cadd89567ebccd7b28b2553996c823c17ffcd4b8) - @RogerSelwyn




## v1.13.1 (2026/07/04)
### 🧰 Maintenance
- [Add icon for mail send service](https://github.com/RogerSelwyn/MS365-Mail/commit/5132f37d50410cca42c17294890f98a1fb7aaf2d) - @RogerSelwyn
- [Add integration diagnostics stub](https://github.com/RogerSelwyn/MS365-Mail/commit/cd7dfeae60fd3c09bb03c0701f4063892095b44e) - @RogerSelwyn
- [Break out update_requirements workflow](https://github.com/RogerSelwyn/MS365-Mail/commit/98df0b8cfaa55428539f256a39bec655d13723d5) - @RogerSelwyn
- [Tidy up beautifulsoup](https://github.com/RogerSelwyn/MS365-Mail/commit/6219c448c48fc4be50e61c52f3bc1f149c328107) - @RogerSelwyn
- [Remove wokflow run on PR](https://github.com/RogerSelwyn/MS365-Mail/commit/b394beded6b644be5a13d58317fa889e2575daaa) - @RogerSelwyn

### ⬆️ Dependencies
- [Bump portalocker to 3.2.0](https://github.com/RogerSelwyn/MS365-Mail/commit/22df114684250b5ee56321bb035b010afcea913b) - @RogerSelwyn

### ✅ Test
- [Increase python version to HA default](https://github.com/RogerSelwyn/MS365-Mail/commit/afc2a55eee760bd792f891f4863ac4f0812ea3b8) - @RogerSelwyn
- [Migrate to uv](https://github.com/RogerSelwyn/MS365-Mail/commit/2766f68ac702949f064e537ee7814ea753395596) - @RogerSelwyn

### 🔖 Release
- [Release 1.13.1](https://github.com/RogerSelwyn/MS365-Mail/commit/afb601104352e27bfab316404f3860f443fc0532) - @RogerSelwyn



## v1.13.1 (2026/07/04)
### 🧰 Maintenance
- [Add icon for mail send service](https://github.com/RogerSelwyn/MS365-Mail/commit/5132f37d50410cca42c17294890f98a1fb7aaf2d) - @RogerSelwyn
- [Add integration diagnostics stub](https://github.com/RogerSelwyn/MS365-Mail/commit/cd7dfeae60fd3c09bb03c0701f4063892095b44e) - @RogerSelwyn
- [Break out update_requirements workflow](https://github.com/RogerSelwyn/MS365-Mail/commit/98df0b8cfaa55428539f256a39bec655d13723d5) - @RogerSelwyn
- [Tidy up beautifulsoup](https://github.com/RogerSelwyn/MS365-Mail/commit/6219c448c48fc4be50e61c52f3bc1f149c328107) - @RogerSelwyn
- [Remove wokflow run on PR](https://github.com/RogerSelwyn/MS365-Mail/commit/b394beded6b644be5a13d58317fa889e2575daaa) - @RogerSelwyn

### ⬆️ Dependencies
- [Bump portalocker to 3.2.0](https://github.com/RogerSelwyn/MS365-Mail/commit/22df114684250b5ee56321bb035b010afcea913b) - @RogerSelwyn
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/66d73900c236c9af107c28e30557753f9ade2ed7) - @actions-user
- [bump actions/checkout from 6 to 7](https://github.com/RogerSelwyn/MS365-Mail/commit/8c8822be36a61d5bf7c63d51a765733b3a164861) - @dependabot[bot]
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/e44dd2496e9c5c7c0c1a5fe599e5c7808d887309) - @actions-user
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/9e54d6d0afc926fec1721cdfb90440548a31f110) - @actions-user

### 📚 Documentation
- [Get the docs deploying again](https://github.com/RogerSelwyn/MS365-Mail/commit/14bf18afe7195fef51133ffbe09251de9c8e921e) - @RogerSelwyn
- [Fix pages](https://github.com/RogerSelwyn/MS365-Mail/commit/5ff53b161c4db73aa2be2ca1b1e63195f1a67c85) - @RogerSelwyn
- [Remove github action to deploy pages](https://github.com/RogerSelwyn/MS365-Mail/commit/bc39b2e837e3b37755346476c3789122181461f4) - @RogerSelwyn

### ✅ Test
- [Increase python version to HA default](https://github.com/RogerSelwyn/MS365-Mail/commit/afc2a55eee760bd792f891f4863ac4f0812ea3b8) - @RogerSelwyn
- [Identify services](https://github.com/RogerSelwyn/MS365-Mail/commit/7cc56134f7afe7fc3da1f2d4cd11b665e35161ca) - @RogerSelwyn
- [Remove test for service](https://github.com/RogerSelwyn/MS365-Mail/commit/1f5219f21b94e99f74da57ffc4cf3171dbb49d50) - @RogerSelwyn
- [Revert to python 3.13](https://github.com/RogerSelwyn/MS365-Mail/commit/ffb9b7e07d541c1f9e1819fbaad9c8f478562a52) - @RogerSelwyn
- [Move testing to python 3.14](https://github.com/RogerSelwyn/MS365-Mail/commit/c491bcf909e0515dc00fb2bb5da6f7f4905a61fd) - @RogerSelwyn
- [Migrate to uv](https://github.com/RogerSelwyn/MS365-Mail/commit/2766f68ac702949f064e537ee7814ea753395596) - @RogerSelwyn
- [Add name to test workflow](https://github.com/RogerSelwyn/MS365-Mail/commit/609189274eea979d1f07019e63c8fc0fe43c7cc4) - @RogerSelwyn

### 🔖 Release
- [Release 1.13.1](https://github.com/RogerSelwyn/MS365-Mail/commit/afb601104352e27bfab316404f3860f443fc0532) - @RogerSelwyn
- [Auto update manifest.json](https://github.com/RogerSelwyn/MS365-Mail/commit/6c4e214bd45a6a8a15ea3a1da341132b58507e60) - @actions-user
- [Auto update manifest.json](https://github.com/RogerSelwyn/MS365-Mail/commit/2f38d7257634700b902a65af055625247ea35916) - @actions-user

### Other
- [Add GitHub Actions workflow for Jekyll deployment](https://github.com/RogerSelwyn/MS365-Mail/commit/2d4d2f93c810f60b8ffebbaa32194d3207846704) - @RogerSelwyn




## v1.13.0 (2026/06/10)
### ✨ Enhancements
- [Add mail_send action with full description for parameters](https://github.com/RogerSelwyn/MS365-Mail/commit/75441cde601d46b8a0dee0bbb4fb0c7ccc591638) - @RogerSelwyn

### 🔖 Release
- [Release v1.13.0](https://github.com/RogerSelwyn/MS365-Mail/commit/5dbc5e7333d681eedf0ffc1581a099a1d19ff670) - @RogerSelwyn




## v1.12.0 (2026/06/09)
### ✨ Enhancements
- [Add ability to have multiple targets](https://github.com/RogerSelwyn/MS365-Mail/commit/22ac2ad38ed708027e878799e37ce099f3dd237a) - @RogerSelwyn

### 🧰 Maintenance
- [Updated to remove deprecation warning](https://github.com/RogerSelwyn/MS365-Mail/commit/9e62b5aab44ffce4b1597e4d5a3fa4287c5521b1) - @RogerSelwyn

### ⬆️ Dependencies
- [update o365 requirement from >=2.1.4 to >=2.1.9](https://github.com/RogerSelwyn/MS365-Mail/commit/7cd06a20eacea054fec91836f647a723a59c8f37) - @dependabot[bot]
- [update portalocker requirement from >=3.1.1 to >=3.2.0](https://github.com/RogerSelwyn/MS365-Mail/commit/d2620635eff119fffa19a35d9a7a9b15eecf8919) - @dependabot[bot]
- [update beautifulsoup4 requirement from >=4.10.0 to >=4.14.3](https://github.com/RogerSelwyn/MS365-Mail/commit/1f261ed2c6e44dda81cb93a07086512f8ac65617) - @dependabot[bot]
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/dcecf0fab705eda831771fe2046faac2898cd70e) - @actions-user

### 📚 Documentation
- [Update changelog with release notes](https://github.com/RogerSelwyn/MS365-Mail/commit/4908f8e99fc7da035e5a0db0962db498166672a9) - @actions-user
- [Update countries available](https://github.com/RogerSelwyn/MS365-Mail/commit/2cf1548dec4a9f780b0d469d638e1263cf635fca) - @RogerSelwyn

### 🔖 Release
- [Release v1.12.0](https://github.com/RogerSelwyn/MS365-Mail/commit/2994fc70a05e0449f144410447111aeadb5020e6) - @RogerSelwyn




## v1.11.0 (2026/04/24)
### ✨ Enhancements
- [Add support for MS365 GCC](https://github.com/RogerSelwyn/MS365-Mail/commit/d31fec3450afa82dab19ade3d7e92131f72c8c6c) - @RogerSelwyn

### ⬆️ Dependencies
- [update pygithub requirement from >=1.51 to >=2.9.1](https://github.com/RogerSelwyn/MS365-Mail/commit/eadd349a6f4a6b52d117a955739ca17431ed45f1) - @dependabot[bot]
- [update o365 requirement from >=2.1.4 to >=2.1.9](https://github.com/RogerSelwyn/MS365-Mail/commit/81aca24476689d1528340d20ca87e149826587fb) - @dependabot[bot]
- [update pytest-homeassistant-custom-component requirement](https://github.com/RogerSelwyn/MS365-Mail/commit/00010ff910ccdb4b52c02b1f11f26dbabba8d0ba) - @dependabot[bot]
- [update beautifulsoup4 requirement from >=4.10.0 to >=4.14.3](https://github.com/RogerSelwyn/MS365-Mail/commit/3bbf293e99236336b3b793921d11f953dedbb2d8) - @dependabot[bot]
- [update portalocker requirement from >=3.1.1 to >=3.2.0](https://github.com/RogerSelwyn/MS365-Mail/commit/e1d08339fc83552944c3faa173baa02d2d55bac4) - @dependabot[bot]
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/b9efd50baf0df6d756c9a90e63a8c403bdbe13ac) - @actions-user

### 📚 Documentation
- [Update services.md](https://github.com/RogerSelwyn/MS365-Mail/commit/b07041925446d54f9bed66d36f3eded8fca72c19) - @RogerSelwyn

### 🔖 Release
- [Release v1.11.0](https://github.com/RogerSelwyn/MS365-Mail/commit/13b7b50da37df2a34754fa7008da723267b31e5b) - @RogerSelwyn




## v1.10.1 (2026/03/09)
### 🧰 Maintenance
- [Add local brand logos](https://github.com/RogerSelwyn/MS365-Mail/commit/3bc61b0c7970aaa6f6d7618f06dc740fdf1da187) - @RogerSelwyn

### ✅ Test
- [Fix tests for CN21V](https://github.com/RogerSelwyn/MS365-Mail/commit/56a9411bacc419cf4532f8cceaad7f08d9d65c2d) - @RogerSelwyn

### 🔖 Release
- [Release v1.10.1](https://github.com/RogerSelwyn/MS365-Mail/commit/b3ccce3076f2c5d3afaf1c656919f8f6b1211e0a) - @RogerSelwyn




## v1.10.0 (2026/02/03)
### ✨ Enhancements
- [add tenant_id support for single-tenant app registrations](https://github.com/RogerSelwyn/MS365-Mail/commit/4592a3bc27695ebd50a906abbc31d8f140573403) - @RogerSelwyn

### 🧰 Maintenance
- [Use ConfigFlowResult instead of FlowResult](https://github.com/RogerSelwyn/MS365-Mail/commit/24e5312836ecab512040f7a3600e24fefae017e6) - @RogerSelwyn
- [Correct ConfigFlowResult usage](https://github.com/RogerSelwyn/MS365-Mail/commit/6f3136e538037d2ea1e7d9e2546fe6103d444895) - @RogerSelwyn
- [Remove device filter from target selector](https://github.com/RogerSelwyn/MS365-Mail/commit/cbc9a7c041dcdb689e0f8cc7ae7b96ad52e89075) - @RogerSelwyn
- [Tweaks for code improvement](https://github.com/RogerSelwyn/MS365-Mail/commit/2b56f93ec12e35bd23aab913f3c49cf789fc3aeb) - @RogerSelwyn
- [Updated JSON formatting](https://github.com/RogerSelwyn/MS365-Mail/commit/51928f90927cfc3004fff6b4892181f42b765ca3) - @RogerSelwyn
- [Resolve linting error](https://github.com/RogerSelwyn/MS365-Mail/commit/89fa0f272c2ef95f29b406aac7158766fce5b1ef) - @RogerSelwyn

### ⬆️ Dependencies
- [bump actions/checkout from 4 to 5](https://github.com/RogerSelwyn/MS365-Mail/commit/b1c342ede61dcf4ac580da11bbb122a14ee40d6b) - @dependabot[bot]
- [bump actions/stale from 9 to 10](https://github.com/RogerSelwyn/MS365-Mail/commit/44e169d6e65f5f81d4bd4e080d2412ff3270e71a) - @dependabot[bot]
- [bump actions/setup-python from 5 to 6](https://github.com/RogerSelwyn/MS365-Mail/commit/bd724d66291f46c37200912562038ea4885f1c97) - @dependabot[bot]
- [bump github/codeql-action from 3 to 4](https://github.com/RogerSelwyn/MS365-Mail/commit/3b605d58cbd151d25b96a5bb047663129585be48) - @dependabot[bot]
- [bump actions/checkout from 5 to 6](https://github.com/RogerSelwyn/MS365-Mail/commit/82b17670f335e77dbff3b854732c2db2b94c918b) - @dependabot[bot]

### 📚 Documentation
- [Update docs to point to generic docs](https://github.com/RogerSelwyn/MS365-Mail/commit/f689a01b24b0c877d7ec2a4d8e73de1db660eae6) - @RogerSelwyn
- [Update README.md](https://github.com/RogerSelwyn/MS365-Mail/commit/f9b246cbe799902c4d2ccc5eb5fddbee8f07b2fd) - @RogerSelwyn

### ✅ Test
- [Fix testing](https://github.com/RogerSelwyn/MS365-Mail/commit/27c674478ea24f7b9c71a4cd8bd19bfb97635bd2) - @RogerSelwyn
- [Update test coverage handling](https://github.com/RogerSelwyn/MS365-Mail/commit/a1b3d277829c1fbef2af0094b21f6538b6187192) - @RogerSelwyn

### 🔖 Release
- [Release v1.10.0](https://github.com/RogerSelwyn/MS365-Mail/commit/d894e0b55e5652205a0af25765cd7ad8c522a190) - @RogerSelwyn

## Past Changes
<details>
  <summary>Changes 2025</summary>

## v1.6.1 (2025/08/06)
### 🐛 Fixes
- [Fix deprecation warning](https://github.com/RogerSelwyn/MS365-Mail/commit/6037dbb97a4a6f1624506decd14969f9ad7124cb) - @RogerSelwyn

### 🧰 Maintenance
- [Migrate to new O365 query methods](https://github.com/RogerSelwyn/MS365-Mail/commit/2decd991ff1a1822b9b38eebad8863b7609231ec) - @RogerSelwyn

### ⬆️ Dependencies
- [Add oauthlib dependency](https://github.com/RogerSelwyn/MS365-Mail/commit/2c73862325721bcffd3afeded79e60b1b8b1d09d) - @RogerSelwyn
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/5bbc94cc2ef8527678c17fa6c4be28cea4eb549d) - @actions-user

### ✅ Test
- [Remove aiohttp-zlib-ng dependency](https://github.com/RogerSelwyn/MS365-Mail/commit/3c0082d70476c1bcbc3e596c5a102cb9cb216256) - @RogerSelwyn
- [Update python to 3.13](https://github.com/RogerSelwyn/MS365-Mail/commit/eee5dc416ee7fed2c617bb85cdb3af33a0a67b39) - @RogerSelwyn

### 🔖 Release
- [Release v1.6.1](https://github.com/RogerSelwyn/MS365-Mail/commit/ee2e5c3bed3c2d364a52052953f2eec41d0708a7) - @RogerSelwyn




## v1.6.0 (2025/06/03)
### 🐛 Fixes
- [Handle race condition for token update](https://github.com/RogerSelwyn/MS365-Mail/commit/fd71fa04ed4ba97dce74c9c52bca5f9d2e71caef) - @RogerSelwyn

### 🧰 Maintenance
- [Update bug_report.yml](https://github.com/RogerSelwyn/MS365-Mail/commit/d16e57fc4d42dba96ac9380d6a0ba2a61de7f26c) - @RogerSelwyn
- [Unpin MSAL](https://github.com/RogerSelwyn/MS365-Mail/commit/de089ae15b8c2788faccc8cdc7c112eda8fa80b2) - @RogerSelwyn
- [Remove deprecated call](https://github.com/RogerSelwyn/MS365-Mail/commit/9f7504015a2164b910d5eb146cdbcf6c6e16030a) - @RogerSelwyn

### ⬆️ Dependencies
- [Update ruff to 0.11.0](https://github.com/RogerSelwyn/MS365-Mail/commit/3c9d3bf827a677174628108eb27aee80c923609c) - @RogerSelwyn
- [Bump python-o365 to 2.1.1](https://github.com/RogerSelwyn/MS365-Mail/commit/33a6475fb4c25c75c7f114821ecc9988398bf1b3) - @RogerSelwyn

### 📚 Documentation
- [Update docs](https://github.com/RogerSelwyn/MS365-Mail/commit/26bb9100087364d05f6e0284b2ac34fb8774ec0d) - @RogerSelwyn
- [Update readme](https://github.com/RogerSelwyn/MS365-Mail/commit/3a095437903cd78fc4d09f693575ba5f5c3a2998) - @RogerSelwyn
- [Correct Nabu Casa URL](https://github.com/RogerSelwyn/MS365-Mail/commit/b1feeab6d67c7bdee386bee4d8a1ea7efb466685) - @RogerSelwyn

### ✅ Test
- [Add .python-version for Rye](https://github.com/RogerSelwyn/MS365-Mail/commit/045c4dea460e386e842e2c9bf6de2af9331c3022) - @RogerSelwyn

### 🔖 Release
- [Release v1.6.0](https://github.com/RogerSelwyn/MS365-Mail/commit/59debe421987e2e5b0bc53497e6d5c6a24d250cb) - @RogerSelwyn




## v1.4.3 (2025/03/14)
### 🐛 Fixes
- [Fix issue with token refresh - pin MSAL to 1.13.1](https://github.com/RogerSelwyn/MS365-Mail/commit/d097e3c11c1cec084ea4cb6cf1c208077f21b1b2) - @RogerSelwyn

### 🧰 Maintenance
- [Make further hint not to put email address in shared mailbox field](https://github.com/RogerSelwyn/MS365-Mail/commit/848a4525daa6eb9d834a3eee64a519c426cea0d8) - @RogerSelwyn
- [Sourcery recommendation](https://github.com/RogerSelwyn/MS365-Mail/commit/945d92d601b9758d2e3d3ba0809d5f857f895420) - @RogerSelwyn
- [Workflow ordering](https://github.com/RogerSelwyn/MS365-Mail/commit/1cf6c444c1afb4d8afe2a3792fda24a2f903955f) - @RogerSelwyn
- [Update bug report](https://github.com/RogerSelwyn/MS365-Mail/commit/8f8ecd1af9c8bfd8e468c1abe3aec76c0bcd7325) - @RogerSelwyn

### ⬆️ Dependencies
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/0badc075c98ee6e1fc5f4c70c05c0961255698b6) - @actions-user

### 🔖 Release
- [Release v1.4.3](https://github.com/RogerSelwyn/MS365-Mail/commit/fdf17b4920cd4f3b5127768b203e7ca019f37180) - @RogerSelwyn




## v1.4.1 (2025/02/24)
### 🐛 Fixes
- [Ensure timezone is set on protocol](https://github.com/RogerSelwyn/MS365-Mail/commit/1dbd1daab8dc73a727733c57f02dde38381e746c) - @RogerSelwyn

### 🔖 Release
- [Release v1.4.1](https://github.com/RogerSelwyn/MS365-Mail/commit/1850adf0c3852cdd11a3cf6a809d6baf88ae5e58) - @RogerSelwyn

## v1.4.0 (2025/02/23)
### ✨ Enhancements
- [Add support for 21Vianet (China)](https://github.com/RogerSelwyn/MS365-Mail/commit/e23faa99497d0e92197cd425cedb3beafb440e22) - @RogerSelwyn

### 📚 Documentation
- [Update bug_report.yml](https://github.com/RogerSelwyn/MS365-Mail/commit/adfc02330bf444bd909590ac38a14fb895aa8902) - @RogerSelwyn

### 🔖 Release
- [Release v1.4.0](https://github.com/RogerSelwyn/MS365-Mail/commit/92844be2dcc198022178f60171350c65e051101d) - @RogerSelwyn

## v1.3.1 (2025/02/17)
### 🐛 Fixes
- [Fix permissions repair text](https://github.com/RogerSelwyn/MS365-Mail/commit/76d96230ae86af841544bcc5c442893934db5575) - @RogerSelwyn

### ⬆️ Dependencies
- [Reduce constraint on O365 dependency](https://github.com/RogerSelwyn/MS365-Mail/commit/602cbf26ca4cbbb53461c32c76e9b51bbfd73f08) - @RogerSelwyn
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/1f9dae230ef7af8bdf87a40cccf697de40121748) - @actions-user

### 🔖 Release
- [Release v1.3.1](https://github.com/RogerSelwyn/MS365-Mail/commit/24f0af98db5775c3c422d7632d59e16e003c58e0) - @RogerSelwyn

## v1.3.0 (2025/02/16)
### 🐛 Fixes
- [Handle expired token/invalid grant](https://github.com/RogerSelwyn/MS365-Mail/commit/12ace955146443dfc9901bf85a7ea69dca08c67f) - @RogerSelwyn

### 🧰 Maintenance
- [Remove incorrect merge item](https://github.com/RogerSelwyn/MS365-Mail/commit/83cfdc29cdcc20fc525ffd2e1f391bc7499ef18d) - @RogerSelwyn
- [Add link to re-configure in Issue text](https://github.com/RogerSelwyn/MS365-Mail/commit/40130925d9a21a60a67b4ea09c7723f8b4ade0ed) - @RogerSelwyn
- [Break account out from permissions](https://github.com/RogerSelwyn/MS365-Mail/commit/a5a253db0cc4919270780dfb707e824b6cd7ec8b) - @RogerSelwyn
- [Tidy up runtime_data](https://github.com/RogerSelwyn/MS365-Mail/commit/bb6a300b77de82e9024fd785cbb7fa812791440e) - @RogerSelwyn
- [Break out token_backend from permissions](https://github.com/RogerSelwyn/MS365-Mail/commit/133ddeb9ba9ee2102bd4a2df5df40a43d805ec00) - @RogerSelwyn

### 📚 Documentation
- [Update installation_and_configuration.md](https://github.com/RogerSelwyn/MS365-Mail/commit/ee2f738b80de4f2a6c28399507de7e4b4283d1e8) - @RogerSelwyn

### 🔖 Release
- [Release v1.3.0](https://github.com/RogerSelwyn/MS365-Mail/commit/7bf8759e435e3e676f13d2769cd1f864a2d95ba9) - @RogerSelwyn

## v1.1.2 (2025/01/25)
### 🐛 Fixes
- [Shorten filename for downloaded attachments](https://github.com/RogerSelwyn/MS365-Mail/commit/52c5ded2b78a83bba1105111aa083d919ed10474) - @RogerSelwyn

### 🧰 Maintenance
- [Add bug reporting templates](https://github.com/RogerSelwyn/MS365-Mail/commit/d4291418858898d2b3c20ac9684cdf4557607865) - @RogerSelwyn

📚 Documentation
- [Update installation_and_configuration.md](https://github.com/RogerSelwyn/MS365-Mail/commit/be97ac26482aa27f777372920d732bdf1ecbcab5) - @spreadman01

### 🔖 Release
- [Release v1.1.2](https://github.com/RogerSelwyn/MS365-Mail/commit/5eb6b3a4918be094336adcdaf69fe3826b1c0bad) - @RogerSelwyn
  
## v1.1.1 (2025/01/14)
### 🧰 Maintenance
- [Correct integration name](https://github.com/RogerSelwyn/MS365-Mail/commit/cf44a08ba89ca3ae9cde9a1eb43428f0bfaf44e8) - @RogerSelwyn

### ⬆️ Dependencies
- [Bump Home Assistant to 2024.12.0](https://github.com/RogerSelwyn/MS365-Mail/commit/e1b081269a93f61248ba16db7e6568109e6d2feb) - @RogerSelwyn

### 📚 Documentation
- [Update CHANGELOG.md](https://github.com/RogerSelwyn/MS365-Mail/commit/0798851d74a5483100d624bc9afab9d074b73b5f) - @RogerSelwyn
- [Update README.md](https://github.com/RogerSelwyn/MS365-Mail/commit/4ca3fafc84af33befe554815cce74027494b94d6) - @RogerSelwyn

### ✅ Test
- [Remove unrequired dependencies](https://github.com/RogerSelwyn/MS365-Mail/commit/9c7e31b4ee2c42d3cb6dce8795ca946e69d135ac) - @RogerSelwyn

### 🔖 Release
- [Release v1.1.1](https://github.com/RogerSelwyn/MS365-Mail/commit/856a5f547590724d7a936893dfa330a995aa4228) - @RogerSelwyn
  
## v1.1.0 (2025/01/05)
### 🧰 Maintenance
- [Use attributes from base class](https://github.com/RogerSelwyn/MS365-Mail/commit/2b398e94ccaf3ec972ddb3516d7ed2092fd11793) - @RogerSelwyn
- [Add protections in line with base](https://github.com/RogerSelwyn/MS365-Mail/commit/c0bf01dc92ae3c20fd6fe8d71b6a89275f52c9de) - @RogerSelwyn

### 📚 Documentation
- [Update CHANGELOG.md](https://github.com/RogerSelwyn/MS365-Mail/commit/8cdd9e54e067e7ccc77a79427c8d3bfcb1ca56c1) - @RogerSelwyn
- [Update README.md](https://github.com/RogerSelwyn/MS365-Mail/commit/c15e36c8a3cb5752118ce7978f1e1c471a8d6cd3) - @RogerSelwyn
- [Update README.md](https://github.com/RogerSelwyn/MS365-Mail/commit/614710047455ef7d6ba63b7a7a78aabbbea55e4e) - @RogerSelwyn
- [Update README.md](https://github.com/RogerSelwyn/MS365-Mail/commit/168df303ab959d092ba5b9db4e793956ff3bae83) - @RogerSelwyn
- [Update index.md](https://github.com/RogerSelwyn/MS365-Mail/commit/2392c258cd05f06729ae87344d34a0cef7e77bf8) - @RogerSelwyn
- [Update authentication.md](https://github.com/RogerSelwyn/MS365-Mail/commit/a7b25567a5a40acd58f4d19cf65a52874a1b2652) - @RogerSelwyn

### ✅ Test
- [Bump pytest-cov to 6.0.0](https://github.com/RogerSelwyn/MS365-Mail/commit/525922f2ce918d42017457df0f9d4757a33000d3) - @RogerSelwyn

### 🔖 Release
- [Release v1.1.0](https://github.com/RogerSelwyn/MS365-Mail/commit/23b06fb48c4169ccc11420a3b9167cde4ad044a0) - @RogerSelwyn

</details>
<details>
  <summary>Changes 2024</summary>


## v1.0.1 (2024/11/30)
### 🧰 Maintenance
- [Update .gitignore](https://github.com/RogerSelwyn/MS365-Mail/commit/f258697a81ea7227a485c958dabae88288689771) - @RogerSelwyn
- [Typo](https://github.com/RogerSelwyn/MS365-Mail/commit/fce74748c244d20029458f31177bd10120afa6d7) - @RogerSelwyn
- [Add support for migration from o365 integration](https://github.com/RogerSelwyn/MS365-Mail/commit/2df43fae99433c31573e4e41f99241cc9470ac36) - @RogerSelwyn

### ⬆️ Dependencies
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/eb332ce4fd0af81ea10908b6bffba8c874312327) - @actions-user

### 📚 Documentation
- [Update CHANGELOG.md](https://github.com/RogerSelwyn/MS365-Mail/commit/e3f5fc5d30ec7abc4594c7999f99d3e2f521c433) - @RogerSelwyn

### ✅ Test
- [Testing improvements](https://github.com/RogerSelwyn/MS365-Mail/commit/6d1d6cbd2fff793a36d3b32fc069925989560316) - @RogerSelwyn

### 🔖 Release
- [Release v1.0.1](https://github.com/RogerSelwyn/MS365-Mail/commit/ef6c7aef5d59fa16bf0f84d69cda1c4aee3d8e0c) - @RogerSelwyn

## v1.0.0 (2024/11/25)
### 🐛 Fixes
- [Fix of shared permissions usage](https://github.com/RogerSelwyn/MS365-Mail/commit/a823386068160f8b8de235467e5183cf3cf43ca7) - @RogerSelwyn
- [Fix issue with escalated permissions caused by previous change](https://github.com/RogerSelwyn/MS365-Mail/commit/5a9ebd70e78aae1e3d1fd7f8d9e2dd2f8a8125fc) - @RogerSelwyn

### 🧰 Maintenance
- [Adjust config flow translations](https://github.com/RogerSelwyn/MS365-Mail/commit/e6c370864039f09e5abc540991d0d1e2373f9c3c) - @RogerSelwyn
- [Changes from testing of ms365_calendar](https://github.com/RogerSelwyn/MS365-Mail/commit/7c789c7a3de8b2868a2dbd5e03de58043ed5893b) - @RogerSelwyn
- [Adjust to use update_reload_and_abort](https://github.com/RogerSelwyn/MS365-Mail/commit/f18fdd386c4a73a2f269ad8a7e4adfa041235b7b) - @RogerSelwyn
- [Remove unnecessary check](https://github.com/RogerSelwyn/MS365-Mail/commit/f7775bc8a8b704dc5654c0720d065471dbfbfcba) - @RogerSelwyn
- [Changes in support of recent HA core changes](https://github.com/RogerSelwyn/MS365-Mail/commit/cd70443f9cd294fdfd263116fd79c0fb317c9e3a) - @RogerSelwyn
- [Remove redundant code](https://github.com/RogerSelwyn/MS365-Mail/commit/8a75a66b8a0d968f935a8fcfaafa6230caea581d) - @RogerSelwyn
- [Remove redundant code](https://github.com/RogerSelwyn/MS365-Mail/commit/e2cb550f76362ac12e2fcdca93650a05b5b90bcc) - @RogerSelwyn
- [Correct translation](https://github.com/RogerSelwyn/MS365-Mail/commit/e7af10125c485939a11ee2388bd8f29b4c16ccd0) - @RogerSelwyn
- [Remove redundant code](https://github.com/RogerSelwyn/MS365-Mail/commit/8882bb1ccb533a0d554a7b815bf6313fa0aab67a) - @RogerSelwyn

### ⬆️ Dependencies
- [Bump python-o365 to 2.0.38](https://github.com/RogerSelwyn/MS365-Mail/commit/0304b2c9de286130a358e485e9963b1d9847ae10) - @RogerSelwyn
- [Bump minimum HA version to 2024.11.0](https://github.com/RogerSelwyn/MS365-Mail/commit/64a2f4aa9ef67cd9218adf69258ee3f29a18c5df) - @RogerSelwyn
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/eb332ce4fd0af81ea10908b6bffba8c874312327) - @actions-user

### 📚 Documentation
- [Add information about notify services](https://github.com/RogerSelwyn/MS365-Mail/commit/4442db1e047c3f97a67ac3e0794e4a6f51cb610d) - @RogerSelwyn
- [Fix documentation config](https://github.com/RogerSelwyn/MS365-Mail/commit/8b851782502042ad65389a8de84791b5617b4573) - @RogerSelwyn

### ✅ Test
- [Add testing](https://github.com/RogerSelwyn/MS365-Mail/commit/a9296b9d8810835c182359e623361a5a8ee32655) - @RogerSelwyn

### 🔖 Release
- [Release v1.0.0](https://github.com/RogerSelwyn/MS365-Mail/commit/586cc94638f9c13499ca71f747b1e71971d42b12) - @RogerSelwyn

## v0.2.0 (2024/10/11)
### ✨ Enhancements
- [Add ability to save attachments to disk](https://github.com/RogerSelwyn/MS365-Mail/commit/5a594ae2dec2ea8c9b98966a69b40533fcb761ef) - @RogerSelwyn

### 📚 Documentation
- [Correct link to docs](https://github.com/RogerSelwyn/MS365-Mail/commit/f7a3f8463dce095d436c3c16b57c0473ad3c2248) - @RogerSelwyn
- [Update docs with config options](https://github.com/RogerSelwyn/MS365-Mail/commit/df79673ad1eb374043ed53e621df020da5be7295) - @RogerSelwyn
- [Add show_body config variable to docs](https://github.com/RogerSelwyn/MS365-Mail/commit/25dbcacab349b20f1b84ccd991658e6dcd2add4f) - @RogerSelwyn

### 🔖 Release
- [Release v0.2.0](https://github.com/RogerSelwyn/MS365-Mail/commit/b6dd96181efead2239baea0581c1a2b3476a10a2) - @RogerSelwyn

## v0.1.4 (2024/10/10)
### 🐛 Fixes
- [Fix error in notification send](https://github.com/RogerSelwyn/MS365-Mail/commit/036cb26b1c26749d6311c9c39431c9eccf2f0c4c) - @RogerSelwyn

### 📚 Documentation
- [Update the docs](https://github.com/RogerSelwyn/MS365-Mail/commit/d62996191d9f5ec1231f1ea7828fe46801d8e85b) - @RogerSelwyn
- [Docs update](https://github.com/RogerSelwyn/MS365-Mail/commit/de76b514476f87f27424a43968156249b51f84d7) - @RogerSelwyn

### 🔖 Release
- [Release v0.1.4](https://github.com/RogerSelwyn/MS365-Mail/commit/afcbf22ce3d399ae8c9e6b75ed6cadcfa299d03c) - @RogerSelwyn

## v0.1.3 (2024/10/07)
### 🐛 Fixes
- [Ensure all calls to O365 library methods are async](https://github.com/RogerSelwyn/MS365-Mail/commit/ba0acb9b25ad4a14de2932f5fcfd4ae9fa40fd82) - @RogerSelwyn

### 🔖 Release
- [Release v0.1.3](https://github.com/RogerSelwyn/MS365-Mail/commit/b4c7136d1e64742ff4c43b7dba3b661028aa72e8) - @RogerSelwyn

## v0.1.2 (2024/09/04)
### 🐛 Fixes
- [Fix issue of o365 library accessing token within the event loop](https://github.com/RogerSelwyn/MS365-Mail/commit/0996193e73cfaa90d0de74c93b4594e5f81d9abb) - @RogerSelwyn

### 🧰 Maintenance
- [Implement Sourcery.ai recomendations](https://github.com/RogerSelwyn/MS365-Mail/commit/5cf9f97574cd679909e26894f2ea5a3ce55940d5) - @RogerSelwyn

### 🔖 Release
- [Release v0.1.2](https://github.com/RogerSelwyn/MS365-Mail/commit/a94c7e128eab80cf39c0ec2bb8005b890444a8f6) - @RogerSelwyn

## v0.1.1 (2024/08/13)
### 🐛 Fixes
- [Handle corrupted token file gracefully with repair](https://github.com/RogerSelwyn/MS365-Mail/commit/e9b1cc10514a33d35939d3873370dc0b03fd5a43) - @RogerSelwyn
- [Extraneous letter](https://github.com/RogerSelwyn/MS365-Mail/commit/dec944ccec0d492a725a82f7023186ed9d0d9e60) - @RogerSelwyn

### 🧰 Maintenance
- [Move coordinator setup code to new _async_setup method](https://github.com/RogerSelwyn/MS365-Mail/commit/2ee4282eec83f075ef12d4782f3ee43aabfb5b7a) - @RogerSelwyn
- [Minimum HA version 2024.8.0](https://github.com/RogerSelwyn/MS365-Mail/commit/eae518e4f5e569d1fffc0716367ef85f74081ccd) - @RogerSelwyn

### 🔖 Release
- [Release v0.1.1](https://github.com/RogerSelwyn/MS365-Mail/commit/43f56798743b6e81a687d7d3ccd38b500e51c8e9) - @RogerSelwyn

## v0.1.0 (2024/07/18)
### ✨ Enhancements
- [Add diagnostics support](https://github.com/RogerSelwyn/MS365-Mail/commit/bbdc0f53f33d5c7485fc4a3105ca51e251143e02) - @RogerSelwyn

### 🐛 Fixes
- [Correct configuration of shared_mailbox](https://github.com/RogerSelwyn/MS365-Mail/commit/2346182c8123b4a7f73b395cc2bf027490981fe7) - @RogerSelwyn

### 🧰 Maintenance
- [Add entity icons](https://github.com/RogerSelwyn/MS365-Mail/commit/10beac89433ca7ff44f028355565e892975dd513) - @RogerSelwyn
- [Code updates in support of standardisation across MS365 integrations](https://github.com/RogerSelwyn/MS365-Mail/commit/80eb85d57f920df58b2e7b42769e2f5a42089d64) - @RogerSelwyn
- [Consolidate sensor code to one place](https://github.com/RogerSelwyn/MS365-Mail/commit/08dc34c9e2ebc6da043eefa31805cd08f24268ad) - @RogerSelwyn
- [Consolidate duplicate code](https://github.com/RogerSelwyn/MS365-Mail/commit/1678928725c6df58984daacf237d556d1ecb0f36) - @RogerSelwyn

### 🔖 Release
- [Release v0.1.0](https://github.com/RogerSelwyn/MS365-Mail/commit/9540c84de3cbb00d170259a633e15833747fb2d6) - @RogerSelwyn

## v0.0.3 (2024/07/08)
### ⬆️ Dependencies
- [Bump O365 to 2.0.35](https://github.com/RogerSelwyn/MS365-Mail/commit/162009be38a38846712688406238553f517c8ae8) - @RogerSelwyn
- [Bump O365 to 2.0.36](https://github.com/RogerSelwyn/MS365-Mail/commit/b6df081d77dbb6dd9f45f2487b154ebf039c7f6d) - @RogerSelwyn
- [Auto update requirements.txt](https://github.com/RogerSelwyn/MS365-Mail/commit/a0905381f6d8aafd398b1d4ed66fe976a357c548) - @actions-user

### 📚 Documentation
- [Update CHANGELOG.md](https://github.com/RogerSelwyn/MS365-Mail/commit/5a4a025e83a4209a6a71dea0c310691f8323fcd9) - @RogerSelwyn

### 🔖 Release
- [Release v0.0.3](https://github.com/RogerSelwyn/MS365-Mail/commit/e5c932e2afd23604fda76a839518f83d5c4132d3) - @RogerSelwyn

## v0.0.2 (2024/06/08)
### 🐛 Fixes
- [Insufficient permissions when enable update configured](https://github.com/RogerSelwyn/MS365-Mail/commit/19e6946c6508a291ecd11a690c3d66bf458d6c38) - @RogerSelwyn
- [Fix invalid default for enable auto reply](https://github.com/RogerSelwyn/MS365-Mail/commit/880c1a76e02fdbb831367b7d7f698b58055f3bf3) - @RogerSelwyn

### 🔖 Release
- [Release v0.0.2](https://github.com/RogerSelwyn/MS365-Mail/commit/3a270b9b8552e3487e8ec6f3a5ddd3efb037c3d9) - @RogerSelwyn

## v0.0.1 (2024/06/04)
Initial release

</details>
