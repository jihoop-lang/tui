# 갤러리에서 글자 폭 확인하기

Jihoop이 설치된 리눅스 x86-64·AArch64, Apple Silicon macOS 또는 Windows x64의 UTF-8 터미널을 사용하세요. 갤러리는 24비트 색상을 사용합니다. Windows에서는 Windows Terminal처럼 VT를 지원하는 콘솔을 선택하세요.

## 갤러리 크기 조절

Git과 `jihoop tool search`를 지원하는 [Jihoop main 브랜치](https://github.com/jihoop-lang/jihoop/tree/main)의
컴파일러를 준비하세요. 카탈로그는 `v0.19.0` 이후에 추가됐습니다.

```sh
jihoop install tui
jihoop tool run tui -- --version
jihoop tool run tui
```

소스를 직접 지정하려면 `jihoop install https://github.com/jihoop-lang/tui.git --branch main`을 사용하세요.

Tab이나 방향키로 색을 바꿔 보세요. 터미널을 24열 13행으로 줄이면 레이블이 짧아집니다. q를 눌러 셸로 돌아가세요.

![jterm에서 실행한 74열 팔레트](@/gallery.png)

[문제 해결](troubleshooting.md)
