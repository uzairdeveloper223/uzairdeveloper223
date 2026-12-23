<img src="https://capsule-render.vercel.app/api?type=waving&color=0:000000,100:0A0A0A&height=220&section=header&text=UZAIR%20MUGHAL&fontSize=72&fontColor=FFFFFF&fontAlign=50&fontAlignY=42&fontFamily=Bebas+Neue&desc=Linux+Kernel+Contributor+%C2%B7+Security+%C2%B7+Full-Stack&descSize=13&descAlignY=64&descColor=888888" width="100%"/>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/hero-light.svg">
  <img width="100%" alt="Uzair Mughal — systems architect and security researcher, AJK, Pakistan" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/hero-dark.svg">
</picture>

**I build at the lowest level I can get away with.** Linux kernel quirks for hardware that should just work, GNU coreutils fixes accepted upstream, raw-socket tooling, and the occasional full-stack app. Secure by design, open by default.

<div align="center">

[![01 · About](https://img.shields.io/badge/01-ABOUT-000000?style=flat-square&labelColor=000000&color=161616)](#about) [![02 · Upstream](https://img.shields.io/badge/02-UPSTREAM-000000?style=flat-square&labelColor=000000&color=161616)](#upstream) [![03 · Works](https://img.shields.io/badge/03-WORKS-000000?style=flat-square&labelColor=000000&color=161616)](#works) [![04 · Toolchain](https://img.shields.io/badge/04-TOOLCHAIN-000000?style=flat-square&labelColor=000000&color=161616)](#toolchain) [![05 · Writing](https://img.shields.io/badge/05-WRITING-000000?style=flat-square&labelColor=000000&color=161616)](#writing) [![06 · Telemetry](https://img.shields.io/badge/06-TELEMETRY-000000?style=flat-square&labelColor=000000&color=161616)](#telemetry) [![07 · Connect](https://img.shields.io/badge/07-CONNECT-000000?style=flat-square&labelColor=000000&color=161616)](#connect)

</div>

---

<a name="about"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-01-system-architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-01-system-architecture-light.svg">
  <img width="100%" alt="01 — About: System Architecture" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-01-system-architecture-dark.svg">
</picture>

I'm **Uzair Mughal** — a systems architect and security researcher in AJK, Pakistan. My work sits where software meets hardware: a Realtek HDA quirk for the ThinkPad X390 merged into the Linux kernel, an `expand`/`unexpand` fix merged into GNU coreutils, Vulkan and logcat patches for Waydroid, and tools shipped to real users.

Most days you'll find me in Neovim reading C and Rust, reverse-engineering protocols, or building the tool I wish already existed.

```text
[ SYSTEM_INIT ]

LOCATION   ·· AJK, Pakistan
FOCUS      ·· Low-level systems · Security · Web3
STACK      ·· Rust · C · Next.js · Android · Python
UPSTREAM   ·· GNU coreutils · Linux kernel
             Waydroid · fastfetch · mk64-player
MISSION    ·· Secure by design. Open by default.
STATUS     ·· ONLINE
```

> *"A system is only as secure as its most complex abstraction. I build at the lowest level to understand the top."*

---

<a name="upstream"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-02-upstream-contributions-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-02-upstream-contributions-light.svg">
  <img width="100%" alt="02 — Open Source: Upstream Contributions" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-02-upstream-contributions-dark.svg">
</picture>

- **GNU coreutils** · [`593d979b5`](https://github.com/coreutils/coreutils/commit/593d979b5) · Dec 2026 — Authored the fix for repeated and conflicting `/` and `+` tab specifiers with zero values in `expand`/`unexpand` (GNU bug [#82267](https://bugs.gnu.org/82267)), with regression tests. Accepted and pushed by maintainer Pádraig Brady.
- **Linux kernel** · [`542127f652`](https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=542127f652) · 2026 — Realtek HDA headset-jack quirk for the Lenovo ThinkPad X390 (`0x17aa:0x2288`). Merged into linux-next and stable.
- **Waydroid / Mesa3D** · [PR #12](https://github.com/waydroid/android_external_mesa3d/pull/12) — Guards Vulkan against unsupported AHB formats. Also [PR #2220](https://github.com/waydroid/waydroid/pull/2220): logcat argument pass-through.
- **fastfetch** · [PR #2137](https://github.com/fastfetch-cli/fastfetch/pull/2137) — Built-in LimeOS logo.
- **mk64-player** · [PR #1](https://github.com/fanomdev/mk64-player/pull/1) — Linux support, per-platform core naming and a double-free fix.

---

<a name="works"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-03-selected-works-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-03-selected-works-light.svg">
  <img width="100%" alt="03 — Shipped: Selected Works" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-03-selected-works-dark.svg">
</picture>

**[MixaBridge](https://github.com/uzairdeveloper223/mixabridge)** · `Godot / GDScript`
Editor addon that automates Mixamo bone mapping, animation retargeting and animation-library creation.

**[Wraith](https://github.com/uzairdeveloper223/Wraith)** · `C / ncurses`
Low-level Linux packet sniffer with raw socket capture, manual protocol parsing, filters, live statistics and a terminal traffic map.

**[OnionHoster](https://github.com/uzairdeveloper223/OnionHoster)** · `Rust / Tauri / React`
Publishes websites and TCP services over Tor on Linux and Android, with file sharing, chat and encrypted configuration backups.

**[FrameAlch](https://framealch.uzair.gt.tc/)** · `WebGL2 / 3D LUT`
Client-side photo editor with GPU colour adjustments and EXIF-preserving JPEG export. Photos stay in the browser.

**[LightPods](https://github.com/uzairdeveloper223/LightPods)** · `Kotlin / Bluetooth LE`
Android companion for AirPods Pro clones: battery levels, ear detection, charging and microphone state decoded from BLE.

**[Captivate](https://github.com/uzairdeveloper223/Captivate)** · `Python / PySide6`
Linux Wi-Fi captive portals, offline website hosting, voucher pages and timed internet sharing.

<details>
<summary><b>More projects →</b></summary>

<br>

- **[Levitate](https://github.com/uzairdeveloper223/Levitate)** — Android air mouse and touchpad for Linux with encrypted QR pairing.
- **[Podium](https://github.com/uzairdeveloper223/Podium)** — Android microphone mixing with encrypted, QR-paired LAN microphones.
- **[SecureCap](https://github.com/uzairdeveloper223/SecureCap)** — Shizuku-based Android 11 screen recording, including `FLAG_SECURE` windows.
- **[Dastak](https://uzairdeveloper223.github.io/dastak/)** — Read-only catalogue for Mirpur's restaurants, markets and pharmacies.
- **[SpotMan](https://github.com/uzairdeveloper223/SpotMan)** — ISP-level Linux hotspot and traffic management control panel.
- **[SitePlod](https://github.com/uzairdeveloper223/SitePlod)** — Zero-config static site deployment platform.
- **[Render Node](https://github.com/uzairdeveloper223/render-node)** — Web dashboard and headless environment for orchestrating Blender renders.
- **[DiCam-3D-Space](https://github.com/uzairdeveloper223/DiCam-3D-Space)** — Hand-tracking AR workspace with OpenCV, MediaPipe, GTK4 and OpenGL.
- **[PulseLink](https://github.com/uzairdeveloper223/PulseLink)** — Android-to-Linux microphone streaming over Wi-Fi, routed through PipeWire.
- **[ChatX](https://chatx-oricin.vercel.app)** · **[FireGram](https://firegram-social-app.vercel.app)** · **[Mystery Mart](https://mystery-mart-app.vercel.app)** — Full-stack apps built with Next.js and Firebase.

</details>

---

<a name="toolchain"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-04-toolchain-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-04-toolchain-light.svg">
  <img width="100%" alt="04 — Daily Drivers: Toolchain" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-04-toolchain-dark.svg">
</picture>

<div align="center">

<img src="https://skillicons.dev/icons?i=linux,ubuntu,bash,rust,c,cpp,java" alt="Linux, Ubuntu, Bash, Rust, C, C++, Java" /><br>
<img src="https://skillicons.dev/icons?i=kotlin,python,js,ts,php,nextjs,react" alt="Kotlin, Python, JavaScript, TypeScript, PHP, Next.js, React" /><br>
<img src="https://skillicons.dev/icons?i=tailwind,nodejs,express,fastapi,flask,firebase,androidstudio" alt="Tailwind, Node.js, Express, FastAPI, Flask, Firebase, Android Studio" /><br>
<img src="https://skillicons.dev/icons?i=neovim,git,github,docker,vercel,cloudflare" alt="Neovim, Git, GitHub, Docker, Vercel, Cloudflare" />

</div>

**LOW-LEVEL** — C · C++ · Rust · Bash · Linux kernel · ALSA / HDA · Waydroid · raw sockets · ncurses

**FULL-STACK / WEB3** — Next.js · React · Node.js · Express · Tailwind · Solidity · Ethereum · smart contracts

**SECURITY & MOBILE** — Web pentesting · OSINT · network analysis · Android (Kotlin / Compose) · Bluetooth LE · reverse engineering

**DAILY DRIVERS** — Neovim · Git · Docker · Vercel · Cloudflare · Godot · Cairo / GTK4

---

<a name="writing"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-05-writing-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-05-writing-light.svg">
  <img width="100%" alt="05 — Long Form: Writing" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-05-writing-dark.svg">
</picture>

- **[Design ISMs](https://uzair.is-a.dev/articles/designisms.html)** — A visual encyclopedia of design movements: Skeuomorphism, Neumorphism, Frutiger Aero and more.
- **[Samsung DeX on Budget Phones](https://uzair.is-a.dev/samsung_dex_guide_oneui8.html)** — Unlocking hidden DeX on budget A-series devices running One UI 8.
- **[The Silent Sky](https://uzair.is-a.dev/TheSilentSky.html)** — Satellite signal injection and the reality behind the "iPad hack" myth.

---

<a name="telemetry"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-06-telemetry-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-06-telemetry-light.svg">
  <img width="100%" alt="06 — Live Signal: Telemetry" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-06-telemetry-dark.svg">
</picture>

<div align="center">

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats-fast.vercel.app/api?username=uzairdeveloper223&show_icons=true&hide_border=true&bg_color=070707&title_color=ffffff&text_color=a3a3a3&icon_color=ffffff&include_all_commits=true&count_private=true">
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats-fast.vercel.app/api?username=uzairdeveloper223&show_icons=true&hide_border=true&bg_color=fafafa&title_color=0a0a0a&text_color=555555&icon_color=0a0a0a&include_all_commits=true&count_private=true">
  <img alt="Uzair's GitHub stats" src="https://github-readme-stats-fast.vercel.app/api?username=uzairdeveloper223&show_icons=true&hide_border=true&bg_color=070707&title_color=ffffff&text_color=a3a3a3&icon_color=ffffff&include_all_commits=true&count_private=true">
</picture>
</p>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats-fast.vercel.app/api/top-langs/?username=uzairdeveloper223&layout=compact&hide_border=true&bg_color=070707&title_color=ffffff&text_color=a3a3a3&icon_color=ffffff&langs_count=6&count_private=true">
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats-fast.vercel.app/api/top-langs/?username=uzairdeveloper223&layout=compact&hide_border=true&bg_color=fafafa&title_color=0a0a0a&text_color=555555&icon_color=0a0a0a&langs_count=6&count_private=true">
  <img alt="Top languages: Rust, C, Python, TypeScript, Kotlin, JavaScript" src="https://github-readme-stats-fast.vercel.app/api/top-langs/?username=uzairdeveloper223&layout=compact&hide_border=true&bg_color=070707&title_color=ffffff&text_color=a3a3a3&icon_color=ffffff&langs_count=6&count_private=true">
</picture>
</p>

<details>
<summary><b>Contribution streak</b></summary>

<br>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=uzairdeveloper223&hide_border=true&background=070707&stroke=1c1c1c&ring=ffffff&fire=a3a3a3&currStreakNum=ffffff&sideNums=ffffff&currStreakLabel=a3a3a3&sideLabels=a3a3a3&dates=6e6e6e">
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=uzairdeveloper223&hide_border=true&background=fafafa&stroke=dedede&ring=0a0a0a&fire=555555&currStreakNum=0a0a0a&sideNums=0a0a0a&currStreakLabel=555555&sideLabels=555555&dates=8a8a8a">
  <img alt="Contribution streak" src="https://streak-stats.demolab.com?user=uzairdeveloper223&hide_border=true&background=070707&stroke=1c1c1c&ring=ffffff&fire=a3a3a3&currStreakNum=ffffff&sideNums=ffffff&currStreakLabel=a3a3a3&sideLabels=a3a3a3&dates=6e6e6e">
</picture>
</p>

</details>

</div>

---

<a name="connect"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-07-establish-connection-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-07-establish-connection-light.svg">
  <img width="100%" alt="07 — Contact: Establish Connection" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/sec-07-establish-connection-dark.svg">
</picture>

**Available for systems work, security audits and full-stack builds.**

[**contact@uzair.is-a.dev**](mailto:contact@uzair.is-a.dev) · [uzair.is-a.dev](https://uzair.is-a.dev) · [CV](https://uzair.is-a.dev/cv.html) · [PDF](https://uzair.is-a.dev/Uzair-Mughal-CV.pdf)

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-000000?style=flat-square&logo=github&logoColor=CCCCCC)](https://github.com/uzairdeveloper223) [![GitLab](https://img.shields.io/badge/GitLab-000000?style=flat-square&logo=gitlab&logoColor=CCCCCC)](https://gitlab.com/uzairdeveloper223) [![Telegram](https://img.shields.io/badge/Telegram-000000?style=flat-square&logo=telegram&logoColor=CCCCCC)](https://t.me/mughal_x22) [![YouTube](https://img.shields.io/badge/YouTube-000000?style=flat-square&logo=youtube&logoColor=CCCCCC)](https://youtube.com/@mughal_x22) [![Discord](https://img.shields.io/badge/Discord-000000?style=flat-square&logo=discord&logoColor=CCCCCC)](https://discord.com/users/mughal_x22) [![Stack Overflow](https://img.shields.io/badge/Stack_Overflow-000000?style=flat-square&logo=stackoverflow&logoColor=CCCCCC)](https://stackoverflow.com/users/24131644)

<br>

[![Donate via Crypto](https://img.shields.io/badge/Donate%20via%20Crypto-000000?style=flat-square&logo=bitcoin&logoColor=CCCCCC)](https://donate.uzairmughal.dev/)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/footer-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/footer-light.svg">
  <img width="100%" alt="Uzair Mughal — uzair.is-a.dev" src="https://raw.githubusercontent.com/uzairdeveloper223/uzairdeveloper223/Master/assets/footer-dark.svg">
</picture>
<img src="https://readme-typing-svg.herokuapp.com?font=JetBrains+Mono&weight=400&size=13&duration=3000&pause=1000&color=AAAAAA&center=true&vCenter=true&repeat=true&width=560&height=30&lines=System+Architecture;Low-Level+Development;Penetration+Tester;Web+Security+Researcher;Zero-Day+Enthusiast" alt="Typing SVG" />

[![Portfolio](https://img.shields.io/badge/uzair.is--a.dev-000000?style=flat-square&logo=googlechrome&logoColor=AAAAAA)](https://uzair.is-a.dev)
[![Email](https://img.shields.io/badge/contact%40uzair.is--a.dev-000000?style=flat-square&logo=gmail&logoColor=AAAAAA)](mailto:contact@uzair.is-a.dev)
[![GitHub](https://img.shields.io/github/followers/uzairdeveloper223?label=github&style=flat-square&logo=github&color=000000&labelColor=000000&logoColor=AAAAAA)](https://github.com/uzairdeveloper223)
[![Twitter](https://img.shields.io/badge/@mughal__x22-000000?style=flat-square&logo=x&logoColor=AAAAAA)](https://twitter.com/mughal_x22)

</div>

<br>

---

<table width="100%" style="border-collapse: collapse; border: none;">
  <tr>
    <td width="50%" valign="top" style="border: none;">
<pre>
[SYSTEM_INIT]

LOCATION  ·· AJK, Pakistan
KERNEL    ·· Linux Kernel Contributor
STACK     ·· Next.js · Android · Rust
MISSION   ·· Secure by design. Open by default.
FOCUS     ·· Low-level Systems, Web3, Pentesting
VIBE      ·· PURE LINUX NERD
</pre>
    </td>
    <td width="50%" valign="top" style="border: none;">
<pre>
[CURRENT_PROCESSES]

> Analyzing kernel syscalls
> Reverse engineering architectures
> Developing high-perf Next.js apps
> Hunting for vulnerabilities
> Compiling AOSP / Waydroid

[STATUS: ONLINE]
</pre>
  </tr>
</table>

---

### // ARSENAL & TOOLCHAIN

<div align="center">
  <img src="https://skillicons.dev/icons?i=linux,ubuntu,bash,rust,c,cpp,java,kotlin,python,js,ts,php" /><br>
  <img src="https://skillicons.dev/icons?i=nextjs,react,tailwind,nodejs,express,fastapi,flask,firebase" /><br>
  <img src="https://skillicons.dev/icons?i=androidstudio,neovim,git,github,docker,vercel,cloudflare" />
</div>

<br>

<table width="100%">
  <tr>
    <td width="33%" valign="top">
      <b>OS & LOW-LEVEL</b><br>
      Linux Kernel<br>
      C / C++ / Rust<br>
      Bash / Shell Scripting<br>
      Waydroid / LimeOS
    </td>
    <td width="33%" valign="top">
      <b>FULL-STACK / WEB3</b><br>
      Next.js / React<br>
      Node.js / Express<br>
      Ethereum / Solidity<br>
      Smart Contracts
    </td>
    <td width="33%" valign="top">
      <b>SECURITY & MOBILE</b><br>
      Web Pentesting / OSINT<br>
      Network Analysis<br>
      Android Native (Compose)<br>
      Kotlin / Java
    </td>
  </tr>
</table>

---

### // EXECUTABLES (SELECTED WORKS)

<table>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://chatx-oricin.vercel.app">ChatX</a></b><br>
      <i>ID-based chat · privacy controls · verified status</i><br>
      <code>Next.js</code> <code>Firebase</code> <code>Vercel</code>
    </td>
    <td width="50%" valign="top">
      <b><a href="https://firegram-social-app.vercel.app">FireGram</a></b><br>
      <i>Social platform · business profiles · verified tiers</i><br>
      <code>Next.js</code> <code>Firebase</code> <code>Cloudinary</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://mystery-mart-app.vercel.app">Mystery Mart</a></b><br>
      <i>E-commerce · crypto payments · seller approval</i><br>
      <code>Next.js</code> <code>Firebase</code> <code>Blockchain</code>
    </td>
    <td width="50%" valign="top">
      <b><a href="http://uzt-todo.rf.gd">UZT Todo</a></b><br>
      <i>Task platform · rewards users with UZT (Sepolia ETH)</i><br>
      <code>Web3</code> <code>Smart Contracts</code> <code>ERC-20</code>
    </td>
  </tr>
</table>

> *"A system is only as secure as its most complex abstraction. I build at the lowest level to understand the top."*

---

### // TELEMETRY & SIGNAL

<div align="center">

<table>
  <tr>
    <td align="center">
      <img src="https://github-readme-stats-fast.vercel.app/api/top-langs/?username=uzairdeveloper223&layout=compact&hide_border=true&bg_color=000000&title_color=888888&text_color=888888&icon_color=888888&langs_count=6&count_private=true" alt="Top Languages">
    </td>
    <td align="center">
      <img src="https://streak-stats.demolab.com?user=uzairdeveloper223&hide_border=true&background=000000&stroke=111111&ring=444444&fire=888888&currStreakNum=888888&sideNums=888888&currStreakLabel=888888&sideLabels=888888&dates=888888" alt="GitHub Streak">
    </td>
  </tr>
</table>

<img src="https://github-readme-activity-graph.vercel.app/graph?username=uzairdeveloper223&hide_border=true&bg_color=000000&color=888888&line=888888&point=888888&area=true&area_color=111111" alt="Activity Graph">

</div>

---

### // ESTABLISH CONNECTION

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-000000?style=flat-square&logo=github&logoColor=888888)](https://github.com/uzairdeveloper223)&nbsp;
[![GitLab](https://img.shields.io/badge/GitLab-000000?style=flat-square&logo=gitlab&logoColor=888888)](https://gitlab.com/uzairdeveloper223)&nbsp;
[![Telegram](https://img.shields.io/badge/Telegram-000000?style=flat-square&logo=telegram&logoColor=888888)](https://t.me/mughal_x22)&nbsp;
[![YouTube](https://img.shields.io/badge/YouTube-000000?style=flat-square&logo=youtube&logoColor=888888)](https://youtube.com/@mughal_x22)&nbsp;
[![Discord](https://img.shields.io/badge/Discord-000000?style=flat-square&logo=discord&logoColor=888888)](https://discord.com/users/mughal_x22)&nbsp;
[![Stack Overflow](https://img.shields.io/badge/Stack_Overflow-000000?style=flat-square&logo=stackoverflow&logoColor=888888)](https://stackoverflow.com/users/24131644)

<br>

[![Donate via Crypto](https://img.shields.io/badge/Donate%20via%20Crypto-000000?style=flat-square&logo=bitcoin&logoColor=888888)](https://donate.uzairmughal.dev/)

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0A0A0A,100:000000&height=100&section=footer" width="100%"/>
