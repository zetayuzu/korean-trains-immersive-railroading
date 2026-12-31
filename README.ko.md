<h1 align="center">Korean Trains Immersive Railroading</h1>

<p align="center">
  <a href="#설치">
  <img alt="Minecraft Java 1.21.1" src="https://img.shields.io/badge/Minecraft-1.21.1-39844A?style=flat-square&amp;labelColor=26364B">
  <img alt="NeoForge 21.1.268" src="https://img.shields.io/badge/NeoForge-21.1.268-C15B28?style=flat-square&amp;labelColor=26364B">
  <img alt="Immersive Railroading 1.11.0" src="https://img.shields.io/badge/IR-1.11.0-2064AC?style=flat-square&amp;labelColor=26364B">
  </a>
</p>

<p align="center">
  <a href="README.md">English</a> · <strong>한국어</strong> · <strong><a href="https://github.com/zetayuzu/korean-trains-immersive-railroading/releases/latest">최신 릴리스</a></strong> · <a href="#설치">설치</a>
</p>

<p align="center">
  <a href="docs/gallery/README.md"><img src="docs/gallery/images/lineup.webp" alt="차량기지에 나란히 선 ITX-청춘, ITX-마음, KTX-Ⅰ, ITX-새마을, KTX-이음, 7315호" width="100%"></a>
</p>

<p align="center">
  왼쪽부터 <a href="docs/gallery/itx-cheongchun.md">ITX-청춘</a> · <a href="docs/gallery/itx-maum.md">ITX-마음</a> · <a href="docs/gallery/ktx-i.md">KTX-Ⅰ</a> · <a href="docs/gallery/itx-saemaeul.md">ITX-새마을</a> · <a href="docs/gallery/ktx-eum.md">KTX-이음</a> · <a href="docs/gallery/7315.md">디젤기관차 7315호</a>
</p>

<p align="center">
  <a href="docs/gallery/ktx-i.md"><img src="docs/gallery/images/ktx-i/curve.webp" alt="곡선 구간의 KTX-Ⅰ 042편성" width="49%"></a>
  <a href="docs/gallery/7315.md"><img src="docs/gallery/images/7315/freight-sunset.webp" alt="해 질 녘 철교를 건너는 7315호 화물열차" width="49%"></a>
</p>

<p align="center">
  <a href="docs/gallery/saemaeul.md">새마을호 객차</a> · <a href="docs/gallery/mugunghwa.md">무궁화호 객차</a> · <a href="docs/gallery/freight.md">화차</a><br>
  <a href="docs/gallery/README.md">차량 사진 (영어)</a> · <a href="docs/trains.ko.md">편성과 운전</a>
</p>

## 설치

Minecraft Java 1.21.1에 [NeoForge 21.1.268](https://neoforged.net/)와 다음 세 모드를 먼저 설치하세요.

- [Immersive Railroading 1.11.0](https://modrinth.com/mod/immersive-railroading/version/U9knVEVP)
- [Track API 1.3](https://modrinth.com/mod/track-api/version/HUL3JKm5)
- [Universal Mod Core 1.3.2-hotfix2](https://modrinth.com/mod/universal-mod-core/version/R7oR1SCO)

1. [최신 릴리스](https://github.com/zetayuzu/korean-trains-immersive-railroading/releases/latest)의 **Assets**에서 이름이 `korean-trains-`로 시작하는 ZIP을 받으세요. `Source code`는 설치 파일이 아닙니다.
2. 게임을 종료한 뒤 **압축을 풀지 말고** ZIP을 게임 폴더의 `config/immersiverailroading/`에 넣으세요. 멀티플레이에서는 서버를 멈추고 서버와 모든 클라이언트에 같은 ZIP을 설치하세요.
3. 게임을 다시 시작하고 크리에이티브 인벤토리에서 `7315`를 검색하세요. [운전 방법](docs/trains.ko.md#drive)

**이미 `resourcepacks/`에 설치했다면** 설정 → 리소스 팩에서 차량팩을 활성화하고 게임을 다시 시작하세요. 이 경우 클라이언트의 `config/immersiverailroading/`에 따로 넣을 필요가 없습니다. 전용 서버에는 `config/immersiverailroading/`을 사용하세요.

**이 팩에서는 KTX와 ITX도 디젤 연료를 씁니다.** [Immersive Engineering](https://www.curseforge.com/minecraft/mc-mods/immersive-engineering/files/6733669)의 바이오디젤을 사용할 수 있습니다. 양쪽 운전실에서 각각 급유하고 시동을 거세요.

[업데이트와 복구](docs/trains.ko.md#update) · [오류 신고](https://github.com/zetayuzu/korean-trains-immersive-railroading/issues) · [기여 안내](CONTRIBUTING.md)

## 제작 및 라이선스

차량 모델과 텍스처를 생성하는 Python 코드와 문서는 AI가 작성했습니다. 사진은 모두 마인크래프트에서 촬영했습니다.

코드와 차량 모델은 [MIT](LICENSE)로 배포합니다. 제3자의 명칭과 로고는 각 권리자에게 귀속됩니다. [참고 자료](src/korean_trains_immersive_railroading/CREDITS.txt)

마인크래프트 비공식 차량팩입니다. Mojang·Microsoft의 승인이나 제휴 없이 제작했습니다.
