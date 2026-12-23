# Jihoop Script 문서

[설치](https://jihoop-lang.github.io/jihoop-script/#install) 후 `jihoop-script repl`에서
`sum(range(10))`을 입력해 보세요. 브라우저에서는 [플레이그라운드](https://jihoop-lang.github.io/jihoop-script/#playground)에서
실행 인자와 표준 입력을 바꿀 수 있습니다.

jpm을 쓴다면 `jpm install jihoop-script --tag v0.1.0`으로 컴파일러와
라이브러리, 오프라인 설명서를 설치합니다. jbuild로 직접 빌드하려면
`--source`를 붙이세요.

## 스크립트 작성하기

- [Jihoop Script](script.md)에서 문법, 함수, 내장 연산과 네이티브 함수 호출을 익힙니다.
- [모듈과 실행 환경](api.md)에서 표준 모듈, 가상 머신과 소스 코드를 찾을 수 있습니다.

`jihoop-script doc script`로 안내서를 열고 `jihoop-script search CSV`로 검색합니다.
한국어 문서를 읽으려면 리눅스에서 아래와 같이 문서 경로를 지정하세요.

```sh
export JIHOOP_DOCS="$(dirname "$(readlink -f "$(command -v jihoop-script)")")/../docs/ko"
jihoop-script doc script
```

`unset JIHOOP_DOCS`로 기본 설정을 복원합니다. `.jhp` 파일의 문법은
[jihoop 언어 안내서](https://jihoop-lang.github.io/jihoop/docs/ko/language/)를 참고하세요.
