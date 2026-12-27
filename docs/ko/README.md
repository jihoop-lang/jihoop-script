# Jihoop Script 문서

[설치](https://jihoop-lang.github.io/jihoop-script/#install) 후 `jihoop-script repl`에서
`sum(range(10))`을 입력해 보세요. 브라우저에서는 [플레이그라운드](https://jihoop-lang.github.io/jihoop-script/#playground)에서
실행 인자와 표준 입력을 바꿀 수 있습니다.

Apple Silicon macOS와 Windows x64에서는 운영체제에 맞는
[파일](https://jihoop-lang.github.io/jihoop-script/#install)을 받아 압축을 푸세요.
`bin/`, `lib/`, `docs/`를 함께 두고 `bin/`을 `PATH`에 추가합니다. Windows의 실행
파일은 `jihoop-script.exe`입니다. CI는 리눅스에서 Apple Silicon용 실행 파일을
교차 컴파일하고 Mach-O 구조와 진입점을 확인한 뒤 배포합니다. 독립 실행 파일을 만들 때는
[빌드 대상 이름](script.md#검사와-빌드)을 참고하세요.

Linux x86-64와 ARM64, Apple Silicon macOS, Windows x64에서 jpm 0.3.0을
쓴다면 `jpm install jihoop-script --tag v0.5.0`으로 컴파일러와 라이브러리,
오프라인 설명서를 설치합니다. jbuild 0.3.0으로 직접 빌드하려면
`--source`를 붙이세요.

## 스크립트 작성하기

- [Jihoop Script](script.md)에서 문법, 함수, 내장 연산과 네이티브 함수 호출을 익힙니다.
  0.5.0에서는 [한 줄로 함수를 정의](script.md#함수와-파이프라인)하고
  [결과 타입을 추론한 네이티브 함수도 호출](script.md#모듈-가져오기)할 수 있습니다.
  값이 없을 때의 처리 방법은 [배송지가 빠진 주문 묶기](script.md#누락된-값과-기본값)에서 살펴보세요.
  [언어 서버](script.md#언어-서버)에서는 `.jhps`와 `.jhp` 파일을 함께 편집하도록
  `jihoop-script lsp`를 설정하는 방법을 설명합니다.
- [모듈과 실행 환경](api.md)에서 표준 모듈, 가상 머신과 소스 코드를 찾을 수 있습니다.

`jihoop-script doc script`로 안내서를 열고 `jihoop-script search CSV`로 검색합니다.
한국어 문서를 읽으려면 `JIHOOP_DOCS`를 설치 폴더의 `docs/ko`로 설정하세요.
예를 들어 리눅스에서는 다음 명령을 사용합니다.

```sh
export JIHOOP_DOCS="$(dirname "$(readlink -f "$(command -v jihoop-script)")")/../docs/ko"
jihoop-script doc script
```

`unset JIHOOP_DOCS`로 기본 설정을 복원합니다. `.jhp` 파일의 문법은
[jihoop 언어 안내서](https://jihoop-lang.github.io/jihoop/docs/ko/language/)를 참고하세요.
