# Nanos Harness for Windows

## 第三方组件与来源

Nanos Harness for Windows

[应用使用许可](LICENSE-WINDOWS.md)只约束 Nanos 自有部分。各组件保留自己的许可、署名及用户权利。此包不含模型权重。模型、插件、外部服务和另行安装的运行时适用各自条款。

**推理引擎。** CPU、Vulkan 和增强引擎使用 [llama.cpp b13171](https://github.com/ggml-org/llama.cpp/tree/88405c1afe4557e6e90e078650d94d61a3a568aa)。增强版含 Nanos 的专家分页改动。各引擎目录保留 MIT 和 LLVM OpenMP 许可。引擎附加声明 (Windows ZIP, third-party/ENGINE-NOTICES.txt)包含 cpp-httplib、Mozilla llamafile、YaRN 及其他工具代码。

CUDA 构建含改动过的 [tandem.cpp v0.6.1](https://github.com/ewhacc/tandem.cpp/tree/6bf15136c20b06490b2b4073669fcb0521132b56) 和 NVIDIA cuBLAS 13.2.1.1。见 引擎许可 (Windows ZIP, cuda/LICENSE-tandem.txt) 和 NVIDIA 许可 (Windows ZIP, cuda/libcublas-LICENSE)。NVIDIA 组件仅限 Nanos 调用。

**运行环境。** Java 组件清单 (Windows ZIP, third-party/JAVA-COMPONENTS.csv)列出 17 个依赖及校验值，许可和署名见 NOTICES (Windows ZIP, third-party/NOTICES.txt) 与 ATTRIBUTION (Windows ZIP, third-party/ATTRIBUTION.txt)。Eclipse Temurin 的运行时条款见 runtime/legal。对应的 OpenJDK 源码压缩包和构建说明 (Windows ZIP, third-party/OpenJDK.txt)在 third-party 目录。微软 VC++ 和通用 C 运行库受微软相应条款约束。WebView2 加载器的许可 (Windows ZIP, WebView2-LICENSE.txt)和声明 (Windows ZIP, WebView2-NOTICE.txt)随包提供。

**界面与文档。** Material Symbols 的子集和调整按 Apache 2.0 (Windows ZIP, ui/Material-LICENSE.txt) 提供。Lobe Icons 见 MIT (Windows ZIP, ui/Brands-LICENSE.txt)。品牌权利归原所有者。PDF 字形和字符映射数据由 Adobe 数据转换，见 字形表 (Windows ZIP, third-party/Adobe-Glyphs.txt) 和 映射表 (Windows ZIP, third-party/Adobe-Mapping.txt)。DeepSeek Harness 的相关许可见 MIT (Windows ZIP, third-party/DeepSeek-Harness-MIT.txt)。

**可选运行时。** Computer Use 和部分插件可在本机使用或另行安装 DeepSeek Harness 0.3.0-rc.2。应用仅带有安装清单和桥接程序，另装组件的许可见各自安装目录，包括 Windows 驱动和 Cordis 的 MIT 声明。Node.js、npm、插件及其依赖单独获取。

## Third-party components and sources

The [application license](LICENSE-WINDOWS.md) covers proprietary Nanos components only. Third-party rights, notices and terms remain in effect. Model weights are separate. Models, plugins, external services and separately installed runtimes have their own terms.

**Engines.** The CPU, Vulkan and enhanced engines use [llama.cpp b13171](https://github.com/ggml-org/llama.cpp/tree/88405c1afe4557e6e90e078650d94d61a3a568aa). The enhanced build includes Nanos expert paging changes. See the MIT and LLVM OpenMP texts in each engine directory and additional notices (Windows ZIP, third-party/ENGINE-NOTICES.txt) for cpp-httplib, Mozilla llamafile, YaRN and utility code.

The CUDA build uses a modified [tandem.cpp v0.6.1](https://github.com/ewhacc/tandem.cpp/tree/6bf15136c20b06490b2b4073669fcb0521132b56) and NVIDIA cuBLAS 13.2.1.1. See the engine license (Windows ZIP, cuda/LICENSE-tandem.txt) and NVIDIA terms (Windows ZIP, cuda/libcublas-LICENSE). Bundled NVIDIA components are for access by Nanos alone.

**Runtimes.** Java libraries (Windows ZIP, third-party/JAVA-COMPONENTS.csv) are identified by version and SHA-256. See notices (Windows ZIP, third-party/NOTICES.txt), credits (Windows ZIP, third-party/ATTRIBUTION.txt), Apache 2.0 (Windows ZIP, third-party/Apache-2.0.txt) and MPL 2.0 (Windows ZIP, third-party/MPL-2.0.txt). OkHttp includes compiled [Public Suffix List data](https://publicsuffix.org/list/public_suffix_list.dat). The Eclipse Temurin runtime uses OpenJDK under GPL v2 with the Classpath Exception where indicated. See runtime/legal, Temurin notice (Windows ZIP, third-party/Temurin-NOTICE.txt), and source archive and build instructions (Windows ZIP, third-party/OpenJDK.txt). The software is based in part on the work of the FreeType Team and the Independent JPEG Group. Microsoft VC++ and Universal CRT components remain subject to applicable Microsoft terms. See the WebView2 Loader license (Windows ZIP, WebView2-LICENSE.txt) and notice (Windows ZIP, WebView2-NOTICE.txt).

**Interface and documents.** Material Symbols subsets and modifications are under Apache 2.0 (Windows ZIP, ui/Material-LICENSE.txt). Lobe Icons are under MIT (Windows ZIP, ui/Brands-LICENSE.txt). Marks belong to their owners. Converted PDF tables use the Adobe Glyph List (Windows ZIP, third-party/Adobe-Glyphs.txt) and mapping resources (Windows ZIP, third-party/Adobe-Mapping.txt). See the DeepSeek Harness MIT notice (Windows ZIP, third-party/DeepSeek-Harness-MIT.txt).

**Optional runtime.** Computer Use and some plugins can use or install DeepSeek Harness 0.3.0-rc.2 separately. This app supplies a lockfile and bridges. See the installed packages for their own notices, including the Windows driver and Cordis MIT terms. Node.js, npm, plugins and their dependencies are obtained separately.
