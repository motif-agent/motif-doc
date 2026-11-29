SVC = os.path.join(S, "svc")
APP = os.path.join(SVC, "app")
DEP = os.path.join(EXAMPLES, "deploy")
P2RUN = os.path.join(S, "p2run")
PG = os.path.join(S, "pg")
OT = os.path.join(S, "otel")
BLOCKS = json.load(open(os.path.join(S, "blocks", "blocks.json"), encoding="utf-8"))


def file_text(path):
    return open(path, encoding="utf-8").read().rstrip("\n")


def unverified(text):
    return f'<div class="note-warn"><b>검증 범위</b> {text}</div>'


ARCH_SVG = """
<figure class="diagram"><svg viewBox="0 0 960 600" role="img" aria-label="Agent Base Code 구성요소 아키텍처">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs>
<rect x="20" y="20" width="620" height="110" rx="10" class="g-app"/>
<text x="36" y="44" class="t-h">앱 코드 (일반 Python)</text>
<rect x="36" y="58" width="138" height="56" rx="7" class="bx"/><text x="105" y="82" class="t-c">@agent</text><text x="105" y="100" class="t-s">에이전트 함수</text>
<rect x="186" y="58" width="138" height="56" rx="7" class="bx"/><text x="255" y="82" class="t-c">@block</text><text x="255" y="100" class="t-s">앱 블록 · 표준 블록 22</text>
<rect x="336" y="58" width="138" height="56" rx="7" class="bx"/><text x="405" y="82" class="t-c">@register</text><text x="405" y="100" class="t-s">도구</text>
<rect x="486" y="58" width="138" height="56" rx="7" class="bx"/><text x="555" y="82" class="t-c">@verifier</text><text x="555" y="100" class="t-s">검증기</text>
<rect x="20" y="160" width="620" height="100" rx="10" class="g-sdk"/>
<text x="36" y="184" class="t-h">motif.agent.sdk</text>
<rect x="36" y="196" width="190" height="50" rx="7" class="bx"/><text x="131" y="218" class="t-c">Context</text><text x="131" y="235" class="t-s">invoke · call · verify · release</text>
<rect x="238" y="196" width="180" height="50" rx="7" class="bx"/><text x="328" y="218" class="t-c">Runtime</text><text x="328" y="235" class="t-s">development · local · run()</text>
<rect x="430" y="196" width="194" height="50" rx="7" class="bx"/><text x="527" y="218" class="t-c">SecurityConfig · 감사 발행기</text><text x="527" y="235" class="t-s">SECURE 조립 · AuditEmitter</text>
<rect x="20" y="290" width="620" height="150" rx="10" class="g-core"/>
<text x="36" y="314" class="t-h">motif.agent.core</text>
<rect x="36" y="326" width="140" height="50" rx="7" class="bx"/><text x="106" y="348" class="t-c">Kernel</text><text x="106" y="365" class="t-s">기본 거부 · Permit</text>
<rect x="186" y="326" width="140" height="50" rx="7" class="bx"/><text x="256" y="348" class="t-c">ManagedEffect</text><text x="256" y="365" class="t-s">효과 저널 계약</text>
<rect x="336" y="326" width="140" height="50" rx="7" class="bx"/><text x="406" y="348" class="t-c">ReceiptAuthority</text><text x="406" y="365" class="t-s">서명 판정 기록</text>
<rect x="486" y="326" width="140" height="50" rx="7" class="bx"/><text x="556" y="348" class="t-c">ReleaseGate</text><text x="556" y="365" class="t-s">송출 판정</text>
<rect x="36" y="384" width="140" height="44" rx="7" class="bx"/><text x="106" y="405" class="t-c">PolicyHolder</text><text x="106" y="420" class="t-s">서명된 정책 번들</text>
<rect x="186" y="384" width="140" height="44" rx="7" class="bx"/><text x="256" y="405" class="t-c">ApprovalLedger</text><text x="256" y="420" class="t-s">승인 1회 소비</text>
<rect x="336" y="384" width="140" height="44" rx="7" class="bx"/><text x="406" y="405" class="t-c">OpenRuns</text><text x="406" y="420" class="t-s">실행 범위 상태</text>
<rect x="486" y="384" width="140" height="44" rx="7" class="bx"/><text x="556" y="405" class="t-c">Labels</text><text x="556" y="420" class="t-s">정보 흐름</text>
<rect x="670" y="20" width="270" height="230" rx="10" class="g-ext"/>
<text x="686" y="44" class="t-h">motif.agent.ext (선택 의존성)</text>
%%EXT_BADGES%%
<text x="686" y="236" class="t-s2">core 계약을 구현해 꽂힘</text>
<rect x="670" y="266" width="270" height="150" rx="10" class="g-ext"/>
<text x="686" y="290" class="t-h">motif.agent.bridge</text>
%%BRIDGE_BADGES%%
<text x="686" y="404" class="t-s2">외부 SDK 호출을 커널로</text>
<rect x="20" y="480" width="920" height="100" rx="10" class="g-out"/>
<text x="36" y="504" class="t-h">외부 시스템</text>
<rect x="36" y="516" width="160" height="48" rx="7" class="bx"/><text x="116" y="545" class="t-c">모델 API</text>
<rect x="212" y="516" width="160" height="48" rx="7" class="bx"/><text x="292" y="545" class="t-c">사내 도구 · DB</text>
<rect x="388" y="516" width="160" height="48" rx="7" class="bx"/><text x="468" y="545" class="t-c">감사 저장소</text>
<rect x="564" y="516" width="160" height="48" rx="7" class="bx"/><text x="644" y="545" class="t-c">OTel Collector</text>
<rect x="740" y="516" width="184" height="48" rx="7" class="bx"/><text x="832" y="537" class="t-c">devtools · viewer</text><text x="832" y="553" class="t-s">매니페스트 · trace</text>
<path d="M330 130 V156" class="ar" marker-end="url(#ah)"/>
<path d="M330 260 V286" class="ar" marker-end="url(#ah)"/>
<path d="M166 440 V512" class="ar" marker-end="url(#ah)"/><text x="174" y="472" class="t-s2">어댑터 (Permit 소비 후)</text>
<path d="M300 440 V512" class="ar" marker-end="url(#ah)"/>
<path d="M670 120 C655 120 655 380 646 380" class="ar dash" marker-end="url(#ah)"/>
<path d="M670 340 C658 340 658 400 646 400" class="ar dash" marker-end="url(#ah)"/>
</svg><figcaption>실선은 호출 방향, 점선은 확장이 core 계약에 꽂히는 지점입니다. 앱과 확장은 core를 거치지 않고 외부 시스템에 닿을 수 없습니다(어댑터는 커널이 Permit을 소비하며 부릅니다).</figcaption></figure>
"""

exec(open(os.path.join(S, "diagrams.py"), encoding="utf-8").read())
ARCH_SVG = ARCH_SVG.replace("%%EXT_BADGES%%", badges_svg(["FileEffectJournal", "FileHeadAnchor", "JsonlAuditSink", "SqliteAuditSink", "OtelBridge", "Ed25519 서명", "KeyRing", "analyzer", "replay", "LangChain", "providers.openai"], 686, 56, 238)[0])
ARCH_SVG = ARCH_SVG.replace("%%BRIDGE_BADGES%%", badges_svg(["MediatedHttp", "HttpxBridge", "MediatedBoto", "model_proxy", "Ruleset", "요청 검사기"], 686, 302, 238)[0])

SEQ_LANES = ["앱", "Context", "커널", "효과 저널", "어댑터", "검증기", "송출 게이트", "감사"]
SEQ_MESSAGES = [
    ("앱", "Context", "runtime.run(실행ID)", "call"),
    ("Context", "감사", "run.started", "call"),
    ("앱", "Context", "도구(ctx, 효과ID, 값)", "call"),
    ("Context", "효과 저널", "intent_recorded", "call"),
    ("Context", "커널", "authorize(경로)", "call"),
    ("커널", "커널", "범위·등록·규칙·권한", "self"),
    ("커널", "Context", "Permit", "reply"),
    ("Context", "효과 저널", "authorized · dispatched", "call"),
    ("Context", "커널", "execute(Permit, 값)", "call"),
    ("커널", "어댑터", "만료·바인딩·digest·가드 확인 후 호출", "call"),
    ("어댑터", "커널", "결과", "reply"),
    ("Context", "효과 저널", "confirmed", "call"),
    ("Context", "감사", "operation.completed", "call"),
    ("앱", "어댑터", "ctx.invoke(모델): 같은 인가·실행, 저널 기록 없음", "note"),
    ("앱", "Context", "ctx.release(값)", "call"),
    ("Context", "검증기", "요구 차원 검증", "call"),
    ("검증기", "Context", "서명된 Receipt", "reply"),
    ("Context", "감사", "verification.completed", "call"),
    ("Context", "송출 게이트", "봉인한 Receipt 집합 + 정책", "call"),
    ("송출 게이트", "Context", "RELEASE / BLOCK / ABSTAIN …", "reply"),
    ("Context", "감사", "release.decided", "call"),
    ("Context", "앱", "ReleaseResult", "reply"),
    ("앱", "Context", "실행 블록 종료", "call"),
    ("Context", "감사", "run.completed", "call"),
]
SEQ_SVG = sequence_svg(SEQ_LANES, SEQ_MESSAGES, "요청 한 번의 시퀀스 다이어그램")
CALL_FLOW_SVG = flow_svg([
    ("start", "ctx.invoke 또는 도구 호출"),
    ("if", "노드 호출 범위(calls) 안?", "거부: node_scope"),
    ("if", "경로에 어댑터가 등록됨?", "거부: unregistered_operation"),
    ("if", "정책·권한·위험·승인 규칙 통과?", "거부: policy_denied 등"),
    ("box", "Permit 발급 (일회용, TTL 30초)"),
    ("box", "도구면 효과 저널에 의도·인가·실행 기록"),
    ("if", "Permit·바인딩·digest·가드 재확인 통과?", "거부: permit_expired 등"),
    ("box", "어댑터 실행"),
    ("end", "결과 반환 (도구: confirmed / failed / unknown)"),
], "호출 한 번의 흐름도", "거부는 모두 MediationDenied 예외이며 reason에 사유 코드가 들어갑니다. 도구가 실행 중 예외를 던지면 결과는 unknown이고 자동 재시도하지 않습니다.")
RELEASE_FLOW_SVG = flow_svg([
    ("start", "ctx.release(값)"),
    ("box", "정책이 요구하는 차원 중 빠진 Receipt 발급"),
    ("if", "판단 중 정책이 그대로인가? (최대 3회)", "BLOCK: policy_changed"),
    ("if", "위조된 Receipt가 없는가?", "BLOCK: forged_receipt"),
    ("if", "FAIL 판정이 없는가?", "BLOCK (허용 시 REVISE): failed"),
    ("if", "모든 차원에 이 값의 Receipt가 있는가?", "ABSTAIN: missing_receipt"),
    ("if", "UNKNOWN 판정이 없는가?", "ABSTAIN / HUMAN_REVIEW: unknown"),
    ("if", "감사 기록 성공?", "BLOCK: audit_unavailable"),
    ("end", "RELEASE: ok, content 반환"),
], "송출 판정 흐름도", "여러 사유가 동시에 해당하면 BLOCK, HUMAN_REVIEW, REVISE, ABSTAIN 순으로 가장 강한 하나를 돌려줍니다(C5).")

DEPLOY_SVG = """
<figure class="diagram"><svg viewBox="0 0 960 420" role="img" aria-label="배포 구성도">
<defs><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs>
<rect x="20" y="150" width="120" height="60" rx="8" class="bx"/><text x="80" y="185" class="t-c">클라이언트</text>
<rect x="170" y="150" width="140" height="60" rx="8" class="bx"/><text x="240" y="176" class="t-c">게이트웨이</text><text x="240" y="194" class="t-s">인증 · TLS · 속도 제한</text>
<rect x="340" y="30" width="360" height="360" rx="12" class="g-core"/>
<text x="356" y="54" class="t-h">Pod: support-agent-0 (StatefulSet)</text>
<rect x="360" y="70" width="320" height="120" rx="8" class="bx"/>
<text x="520" y="94" class="t-c">컨테이너: FastAPI + uvicorn (uid 10001)</text>
<text x="520" y="116" class="t-s">uvicorn 워커 1개 · lifespan으로 저널 닫기</text>
<text x="520" y="136" class="t-s">Runtime.local(SECURE) · support_agent</text>
<text x="520" y="156" class="t-s">/v1/answer · /readyz · /healthz</text>
<text x="520" y="176" class="t-s">읽기 전용 루트 · capabilities 없음</text>
<rect x="360" y="210" width="150" height="80" rx="8" class="bx"/><text x="435" y="234" class="t-c">PVC data</text><text x="435" y="254" class="t-s">effects.jsonl · anchor</text><text x="435" y="272" class="t-s">audit.jsonl (0600)</text>
<rect x="530" y="210" width="150" height="80" rx="8" class="bx"/><text x="605" y="234" class="t-c">Secret keys</text><text x="605" y="254" class="t-s">receipt.pem · anchor.key</text><text x="605" y="272" class="t-s">bundle.json · .pub.pem</text>
<rect x="360" y="306" width="320" height="66" rx="8" class="bx"/><text x="520" y="332" class="t-c">발급자(별도 환경)</text><text x="520" y="352" class="t-s">bundle.pem으로 정책 번들 서명 → Secret 갱신</text>
<rect x="760" y="30" width="180" height="70" rx="8" class="bx"/><text x="850" y="62" class="t-c">모델 API</text><text x="850" y="82" class="t-s">model 어댑터</text>
<rect x="760" y="120" width="180" height="70" rx="8" class="bx"/><text x="850" y="152" class="t-c">PostgreSQL</text><text x="850" y="172" class="t-s">질의 소스 · 감사(선택)</text>
<rect x="760" y="210" width="180" height="70" rx="8" class="bx"/><text x="850" y="242" class="t-c">OTel Collector</text><text x="850" y="262" class="t-s">OTLP HTTP :4318</text>
<rect x="760" y="300" width="180" height="70" rx="8" class="bx"/><text x="850" y="332" class="t-c">백업</text><text x="850" y="352" class="t-s">PVC 스냅숏</text>
<path d="M140 180 H166" class="ar" marker-end="url(#ah2)"/>
<path d="M310 180 H356" class="ar" marker-end="url(#ah2)"/>
<path d="M680 100 H756" class="ar" marker-end="url(#ah2)"/>
<path d="M680 150 H756" class="ar" marker-end="url(#ah2)"/>
<path d="M680 170 L756 245" class="ar" marker-end="url(#ah2)"/>
<path d="M510 250 H526" class="ar dash"/>
<path d="M510 270 L756 335" class="ar dash" marker-end="url(#ah2)"/>
<path d="M605 306 V294" class="ar dash" marker-end="url(#ah2)"/>
<path d="M435 206 V194" class="ar" marker-end="url(#ah2)"/>
</svg><figcaption>Pod 하나가 자기 볼륨의 효과 저널과 감사 파일을 독점합니다(파일 잠금). 정책 번들 서명 키는 Pod에 들어가지 않고 발급자 환경에만 있습니다.</figcaption></figure>
"""

ARCH = doc("con", "개념", "C0. 아키텍처", "구성요소, 계층의 의존 방향, 요청 한 번의 흐름을 차례로 봅니다. 직접 눌러 보며 따라가려면 <a href='#play'>플레이그라운드</a>를 여세요.",
    "<h2>구성요소</h2>" + ARCH_SVG
    + "<h2>계층과 의존 방향</h2><div class='motion' data-scenes='0'></div>"
    + "<details class='more'><summary>계층별 책임 표</summary>" + table(["계층", "책임", "가져올 수 있는 것"], [
        ["앱 코드", "에이전트·블록·도구·검증기. 일반 Python", "<code>motif.agent.sdk</code>, <code>motif.agent.blocks</code>, <code>motif.agent.ext</code>"],
        ["<code>motif.agent.sdk</code>", "공개 API, 실행 수명주기, SECURE 구성 검증·조립, 감사 발행", "<code>motif.agent.core</code>"],
        ["<code>motif.agent.core</code>", "커널, 정책, Receipt, 송출 게이트, 효과 저널 계약, 승인, 라벨, 실행 식별자", "표준 라이브러리"],
        ["<code>motif.agent.ext</code>", "core 계약의 구현: 영속 저장소, 감사 저장소, OTel, 서명, 분석기", "<code>motif.agent.core</code> + 선택 의존성"],
        ["<code>motif.agent.bridge</code>", "외부 SDK·프로세스 경계를 커널 경로로 바꾸는 장치", "<code>motif.agent.core</code> + 전송 라이브러리"],
        ["<code>motif.agent.blocks</code>", "표준 블록 22종과 짝 검증기", "<code>motif.agent.sdk</code>"],
        ["<code>motif.agent.devtools</code>, <code>motif.viewer</code>", "매니페스트, CLI, 뷰어. 실행 통제에는 관여하지 않음", "core, sdk, ext, viewer"]]) + "<p class='muted'>이 방향은 <code>tests/conformance/test_architecture_fitness.py</code>가 고정합니다.</p></details>"
    + "<h2>요청 한 번의 흐름</h2>" + SEQ_SVG
    + "<details class='more'><summary>흐름도와 단계별 설명</summary><h3>호출 한 번</h3>" + CALL_FLOW_SVG + "<h3>송출 판정</h3>" + RELEASE_FLOW_SVG + "<h3>단계별 설명</h3><ol class='plain'><li>앱이 <code>runtime.run(실행ID, 주체)</code>로 실행을 엽니다. 실행 범위 상태는 <code>OpenRuns</code>의 한 항목에만 생깁니다.</li><li>에이전트가 <code>ctx.invoke</code>나 도구를 부르면 SDK가 호출 범위를 확인하고, 커널이 규칙(정책·권한·위험 등급·승인)을 검사해 Permit을 발급합니다.</li><li>도구는 효과 저널에 의도를 먼저 기록한 뒤 커널이 Permit을 소비하며 어댑터를 부릅니다.</li><li><code>ctx.release</code>는 정책이 요구하는 검증기를 실행해 서명된 Receipt를 받고, 봉인한 Receipt 집합을 송출 게이트가 평가합니다.</li><li>모든 단계가 감사 이벤트로 남고, OTel 브리지가 있으면 같은 단위가 span이 됩니다.</li><li>실행 블록을 나가면 종료 이벤트를 기록하고 실행 범위 상태가 한 번에 사라집니다.</li></ol></details>")

secure_code = file_text(os.path.join(DEP, "secure_runtime.py"))
SECURE_REPORT = """secure
policy_bundle active
risk_tiering active
execution_guard active
permission_policy active
delegation_control active
signed_delegation not_declared
sealed_release active
approval not_declared
environment_evidence not_declared
durable_effect_journal active
receipt_key_secrecy not_declared
receipt_asymmetric active
replay_guard_durable not_declared
state_rollback_floor not_declared
label_asymmetric not_declared
information_flow not_declared
audit active
release ok {"answer":"규정: 연차휴가는 입사 1년 후 15일이 부여된다."}"""

P1 = doc("dep", "배포", "P1. 운영(SECURE) 구성 만들기", "튜토리얼의 문의 에이전트를 운영 구성으로 조립합니다. 정책은 서명된 번들, 도구 효과는 앵커가 붙은 영속 저널, 검증 기록은 Ed25519 서명, 감사는 파일로 남깁니다.",
    "<h2>개발 구성과 무엇이 다른가</h2>" + table(["항목", "<code>Runtime.development</code>", "이 예제의 운영 구성"], [
        ["정책", "코드 안 레이어(development)", "발급자가 서명한 <code>PolicyBundle</code>. 공개키로만 검증"],
        ["권한", "검사 안 함", "<code>StaticDirectory</code>: 요청자·서비스·에이전트가 모두 권한을 가져야 실행"],
        ["Receipt 서명", "공개 개발 키", "Ed25519 <code>receipt.pem</code>"],
        ["효과 저널", "메모리", "<code>FileEffectJournal</code> + <code>FileHeadAnchor</code>(롤백 탐지)"],
        ["감사", "선택, 실패해도 진행", "필수, 기록 실패 시 실행을 막음(fail-closed)"],
        ["시계", "2026-01-01에 멈춘 가상 시계", "실제 UTC(<code>wall_clock</code>)"]])
    + "<h2>키와 번들</h2><p>정책 번들 서명 키는 서비스에 두지 않습니다. 발급자 환경에서 번들을 서명해 파일로 내보내고, 서비스는 서명된 번들과 공개키만 받습니다.</p>"
    + table(["파일", "있는 곳", "용도"], [
        ["<code>bundle.pem</code>", "발급자만", "정책 번들 서명 개인키"],
        ["<code>bundle.json</code>", "서비스 Secret", "서명된 정책 번들(<code>encode_bundle</code>)"],
        ["<code>bundle.pub.pem</code>", "서비스 Secret", "번들 검증 공개키"],
        ["<code>receipt.pem</code>", "서비스 Secret", "Receipt 서명 개인키(Ed25519)"],
        ["<code>anchor.key</code>", "서비스 Secret", "효과 저널 앵커 HMAC 키(32바이트)"]])
    + "<h2>절차</h2><ol class='steps plainsteps'>"
    + "<li>서비스 키를 만듭니다." + snippet(file_text(os.path.join(DEP, "make_keys.py")), "python", "examples/deploy/make_keys.py") + shell("uv run python -m examples.deploy.make_keys keys", "service keys written to keys") + "</li>"
    + "<li>발급자 환경에서 정책 번들을 서명합니다. 허용 권한과 경로 위험 등급, 요구 검증 차원이 번들에 들어갑니다. 번들을 바꾸면 버전을 올립니다." + snippet(file_text(os.path.join(DEP, "issue_bundle.py")), "python", "examples/deploy/issue_bundle.py") + shell("uv run python -m examples.deploy.issue_bundle issuer keys 1", "bundle support-policy@1 written to keys") + "</li>"
    + "<li>런타임을 조립합니다. 주체(<code>PRINCIPAL</code>)의 세 신원 모두에 권한을 주는 것에 유의하세요. 권한 검사는 요청자, 서비스, 에이전트의 교집합입니다." + snippet(secure_code, "python", "examples/deploy/secure_runtime.py") + "</li>"
    + "<li>보호 상태와 첫 실행을 확인합니다. 저장소 루트에 확인용 스크립트를 두고 실행합니다." + snippet(file_text(os.path.join(P2RUN, "check_secure.py")), "python", "check_secure.py") + shell("uv run python check_secure.py", SECURE_REPORT) + "<p class='expect'><code>not_declared</code>는 이 앱이 쓰지 않는 통제(승인, 환경 증적, 정보 흐름 라벨 등)입니다. 꺼진 통제가 있으면 <code>disabled</code>로 나옵니다.</p></li></ol>"
    + "<h2>꼭 알아야 할 동작</h2>"
    + "<h3>변조된 번들은 거부됩니다</h3>" + snippet("BundleRejected core/bundle.py: rejection: forged", "text", "bundle.json의 default_risk를 고친 뒤 시작")
    + "<h3>재시작 후 같은 실행 ID는 쓸 수 없습니다</h3><p>영속 저널은 효과 ID를 프로세스를 넘어 기억합니다. 실행 ID로 효과 ID를 만들기 때문에, 재시작 후 같은 실행 ID를 다시 쓰면 거부됩니다. 서비스는 요청마다 UUID 실행 ID를 씁니다(P2).</p>" + snippet("motif.agent.core.effects.IllegalTransition: core/effects.py: effect: 'check-1:search' already has a record", "text", "같은 실행 ID로 두 번째 프로세스 실행")
    + "<h3>파일 권한</h3><p>효과 저널, 앵커, 감사 파일은 0600으로 만들어집니다. 이미 있는 파일이 그룹·기타 사용자에게 열려 있으면 열기 전에 거부합니다. 볼륨 권한을 바꾸는 플랫폼 설정(k8s <code>fsGroup</code>)에 주의하세요(P4).</p>"
    + "<h3>모델 연결</h3><p>예제의 기본 모델은 질문과 근거를 되돌려 주는 <code>echo_model</code>입니다. 실제 모델은 <code>ModelFunction</code> 형태의 함수를 <code>build_runtime(..., model=...)</code>에 넘겨 연결합니다. 공급자 SDK는 <code>motif.agent.ext.providers</code> 계층에서만 가져오도록 시험이 강제합니다(<a href='#e1'>E1</a>).</p>"
    + snippet(file_text(os.path.join(DEP, "model.py")), "python", "examples/deploy/model.py"))

server_code = file_text(os.path.join(DEP, "server.py"))
P2_OUT = open(os.path.join(P2RUN, "out.txt"), encoding="utf-8").read().splitlines()
P2 = doc("dep", "배포", "P2. FastAPI 서비스로 감싸기", "프레임워크는 API 서버를 제공하지 않습니다. 튜토리얼과 같은 FastAPI로 P1의 운영 런타임을 HTTP에 노출합니다. 코드는 examples 저장소의 <code>examples/deploy/server.py</code>이고 <code>tests/deploy/test_deploy_server.py</code>가 동작을 고정합니다.",
    "<h2>엔드포인트</h2>" + table(["경로", "메서드", "설명", "응답"], [
        ["<code>/v1/answer</code>", "POST", "본문 <code>{\"question\": \"...\"}</code>(공백만 있으면 안 되고 최대 4000자). 요청마다 새 실행", "<code>run_id</code>, <code>decision</code>, <code>reason</code>, <code>answer</code>, <code>diagnostics</code>"],
        ["<code>/readyz</code>", "GET", "SECURE이고 실행 거부 상태가 아니며 꺼진 통제가 없으면 200", "200 또는 503"],
        ["<code>/healthz</code>", "GET", "프로세스 생존", "200"]])
    + "<h2>코드</h2>" + snippet(server_code, "python", "examples/deploy/server.py")
    + "<h2>설계 메모</h2><ul class='plain'>"
    "<li><b>튜토리얼과 같은 모양입니다.</b> 런타임은 앱 생성 시 한 번, 실행은 요청마다 <code>req-&lt;uuid&gt;</code>로 엽니다. 응답의 <code>run_id</code>로 감사 기록을 찾습니다(A8).</li>"
    "<li><b>입력 검증은 pydantic이 실행 전에 합니다.</b> 형식이 틀린 요청은 실행을 열지 않고 422로 끝나므로 감사·저널에 흔적을 남기지 않습니다.</li>"
    "<li><b>막힌 답은 200입니다.</b> <code>decision: block</code>은 정책 판단이지 오류가 아닙니다. 예외는 전역 핸들러가 500과 예외 클래스 이름만 돌려주고 메시지는 숨깁니다(<code>MediationDenied</code> 등).</li>"
    "<li><b>워커는 하나입니다.</b> 효과 저널은 배타 파일 잠금을 잡으므로 같은 볼륨에 프로세스 둘을 띄울 수 없습니다. <code>main()</code>이 <code>workers=1</code>로 띄우고, 늘릴 때는 Pod(볼륨)를 늘립니다(P4).</li>"
    "<li><b>종료 시 저널을 닫습니다.</b> <code>lifespan</code>이 종료 단계에서 <code>FileEffectJournal.close()</code>로 잠금을 풉니다. 시험이 재시작 후 같은 볼륨을 다시 여는 것을 확인합니다.</li>"
    "<li>인증, TLS, 속도 제한은 없습니다. 앞단 게이트웨이에서 처리합니다.</li></ul>"
    + "<h2>로컬 실행</h2><p>P1에서 만든 <code>keys</code>를 씁니다.</p>" + shell("AGENT_DATA_DIR=data AGENT_KEYS_DIR=keys PORT=18080 uv run python -m examples.deploy.server")
    + shell("curl -s localhost:18080/readyz\ncurl -s -X POST localhost:18080/v1/answer -H 'Content-Type: application/json' \\\n  -d '{\"question\":\"제 번호 010-1234-5678, 연차는 며칠인가요?\"}'\ncurl -s -X POST localhost:18080/v1/answer -H 'Content-Type: application/json' -d '{\"question\":\"   \"}'",
        "\n".join(line for line in P2_OUT if not line.startswith("$")))
    + "<p class='expect'>세 번째 요청은 422입니다. 서버 로그에는 <code>\"POST /v1/answer HTTP/1.1\" 422 Unprocessable Content</code>가 남습니다.</p>"
    + "<h2>시험</h2><p><code>TestClient</code>로 준비 상태, 요청별 실행 ID, 막힌 답의 200 응답, 형식 오류 422, 예외 메시지 숨김, 종료 후 잠금 해제를 확인합니다.</p>" + shell("uv run pytest tests/deploy -q"))

dockerfile = file_text(os.path.join(DEP, "Dockerfile"))
P3 = doc("dep", "배포", "P3. Docker 이미지", "프레임워크는 PyPI에 없으므로 저장소에서 휠을 빌드해 이미지에 넣습니다. 의존성도 휠로 미리 받아 두어 빌드 중 외부 접속 없이 설치합니다.",
    "<h2>빌드 컨텍스트</h2>" + snippet("examples/deploy/\n├── Dockerfile\n├── .dockerignore\n├── wheels/      # motif_agent, motif.viewer, cryptography, fastapi, uvicorn과 의존성 휠\n├── support_agent.py · model.py · secure_runtime.py · server.py\n├── k8s/\n└── aws/", "text", "빌드 컨텍스트")
    + "<h2>절차</h2><ol class='steps plainsteps'>"
    + "<li>저장소에서 프레임워크 휠을 빌드합니다." + shell("uv build --wheel --all-packages -o examples/deploy/wheels", "Successfully built examples/deploy/wheels/motif_agent-0.1.0-py3-none-any.whl\nSuccessfully built examples/deploy/wheels/motif_viewer-0.1.0-py3-none-any.whl") + "</li>"
    + "<li>이미지 플랫폼용 의존성 휠을 받습니다(wheelhouse). 망이 분리된 빌드 환경에서도 같은 방식입니다." + shell("python3 -m pip download --dest examples/deploy/wheels --only-binary=:all: \\\n  --platform manylinux2014_x86_64 --platform manylinux_2_28_x86_64 \\\n  --python-version 3.12 --implementation cp \"cryptography>=43\" fastapi uvicorn") + "</li>"
    + "<li>Dockerfile입니다. 비루트 사용자(uid 10001), 데이터 볼륨, 헬스체크를 둡니다. 키는 이미지에 넣지 않습니다." + "<code>examples/deploy</code>를 그대로 <code>examples.deploy</code> 패키지로 복사해 저장소와 같은 import 경로를 씁니다." + snippet(dockerfile, "bash", "examples/deploy/Dockerfile") + "<p><code>.dockerignore</code>는 허용 목록입니다. 모두 제외한 뒤 휠과 앱 파일 네 개만 넣으므로 <code>keys</code>나 <code>data</code>가 실수로 이미지에 들어가지 않습니다.</p>" + snippet(file_text(os.path.join(DEP, ".dockerignore")), "text", "examples/deploy/.dockerignore") + "</li>"
    + "<li>빌드합니다." + shell("docker build -t support-agent:0.1.0 examples/deploy", "naming to docker.io/library/support-agent:0.1.0 done") + "</li>"
    + "<li>실행합니다. 키 디렉터리는 읽기 전용으로, 데이터는 볼륨으로 붙이고 루트 파일시스템도 읽기 전용으로 둡니다. 두 디렉터리의 소유자는 uid 10001이어야 합니다." + shell("docker run -d --name support-agent -p 8080:8080 --read-only --tmpfs /tmp \\\n  -v $PWD/keys:/run/secrets/agent:ro -v agent-data:/var/lib/agent support-agent:0.1.0") + shell("curl -s localhost:8080/readyz\ncurl -s -X POST localhost:8080/v1/answer -H 'Content-Type: application/json' \\\n  -d '{\"question\":\"제 번호 010-1234-5678, 연차는 며칠인가요?\"}'",
        "\n".join(line for line in P2_OUT[:4] if not line.startswith("$"))) + "</li>"
    + "<li>재시작과 종료를 확인합니다. 재시작 후에도 저널과 앵커를 다시 열어 정상 응답하고, <code>docker stop</code>은 종료 코드 0입니다." + shell("docker restart support-agent && docker stop support-agent\ndocker inspect --format 'exit={{.State.ExitCode}}' support-agent", "exit=0") + "</li></ol>"
    + "<div class='callout'>이 문서의 검증 환경에서는 포트 매핑 대신 <code>--network host</code>로 실행했습니다. 위 명령의 <code>-p 8080:8080</code>은 일반 Docker 환경 기준입니다.</div>")

def yaml_of(name):
    return file_text(os.path.join(DEP, "k8s", name))


P4 = doc("dep", "배포", "P4. Kubernetes", "StatefulSet으로 Pod마다 자기 볼륨을 갖게 하고, 키는 Secret으로, 접근은 NetworkPolicy로 제한합니다.",
    "<h2>배포 구성</h2>" + DEPLOY_SVG + unverified("매니페스트는 실제 Kubernetes v1.30 API 서버(k3s)에 <code>kubectl apply --dry-run=server</code>로 적용해 스키마·승인 검사를 통과했고, Secret은 실제로 만들었습니다. 이 검증 환경은 중첩 컨테이너를 실행할 수 없어 Pod가 실제로 떠서 요청을 받는 것까지는 확인하지 못했습니다. 컨테이너 자체의 동작은 P3에서 확인했습니다.")
    + "<h2>왜 Deployment가 아니라 StatefulSet인가</h2><ul class='plain'><li>효과 저널, 앵커, 감사 파일은 한 프로세스가 배타 잠금(<code>flock</code>)으로 독점합니다. 여러 Pod가 한 볼륨을 공유할 수 없습니다.</li><li>프레임워크는 로컬 POSIX 파일시스템과 단일 호스트를 전제로 합니다. NFS 같은 공유 파일시스템은 전제 밖입니다.</li><li>StatefulSet의 <code>volumeClaimTemplates</code>는 Pod마다 독립 볼륨(ReadWriteOnce)을 줍니다. Pod를 늘리면 각 Pod가 자기 저널을 갖는 독립 인스턴스가 됩니다. 요청마다 새 실행 ID를 쓰므로 Pod 사이에 공유할 실행 상태가 없습니다.</li></ul>"
    + "<h2>절차</h2><ol class='steps plainsteps'>"
    + "<li>이미지를 레지스트리에 올리거나 노드에 적재합니다(로컬 클러스터는 <code>kind load docker-image</code> 등).</li>"
    + "<li>네임스페이스를 만듭니다." + snippet(yaml_of("namespace.yaml"), "text", "namespace.yaml") + shell("kubectl apply -f namespace.yaml", "namespace/support-agent created") + "</li>"
    + "<li>서비스 키로 Secret을 만듭니다. 발급자 개인키(<code>bundle.pem</code>)는 넣지 않습니다." + shell("kubectl -n support-agent create secret generic support-agent-keys \\\n  --from-file=keys/receipt.pem --from-file=keys/anchor.key \\\n  --from-file=keys/bundle.pub.pem --from-file=keys/bundle.json", "secret/support-agent-keys created") + "</li>"
    + "<li>StatefulSet입니다." + snippet(yaml_of("statefulset.yaml"), "text", "statefulset.yaml") + "</li>"
    + "<li>Service와 NetworkPolicy입니다. 예시는 <code>gateway</code> 네임스페이스에서 오는 트래픽만 허용합니다." + snippet(yaml_of("service.yaml"), "text", "service.yaml") + snippet(yaml_of("networkpolicy.yaml"), "text", "networkpolicy.yaml") + "</li>"
    + "<li>적용합니다." + shell("kubectl apply -f statefulset.yaml -f service.yaml -f networkpolicy.yaml", "statefulset.apps/support-agent created (server dry run)\nservice/support-agent created (server dry run)\nnetworkpolicy.networking.k8s.io/support-agent created (server dry run)") + "<p class='expect'>위 출력은 서버 dry-run 결과입니다. 실제 클러스터에서는 <code>(server dry run)</code> 없이 나옵니다.</p></li>"
    + "<li>확인합니다." + shell("kubectl -n support-agent rollout status statefulset/support-agent\nkubectl -n support-agent port-forward svc/support-agent 8080:80\ncurl -s localhost:8080/readyz") + "</li></ol>"
    + "<h2>설정별 이유</h2>" + table(["설정", "이유"], [
        ["<code>fsGroupChangePolicy: OnRootMismatch</code>", "기본값(Always)이면 마운트할 때마다 볼륨의 파일 권한을 그룹 읽기·쓰기로 바꿉니다. 그러면 0600이어야 할 저널·감사 파일이 그룹에 열려 런타임이 재시작 시 파일을 거부합니다. 루트 디렉터리가 맞으면 건너뛰게 합니다"],
        ["<code>defaultMode: 0440</code>", "Secret 파일을 소유자와 그룹(fsGroup 10001)만 읽게 합니다"],
        ["<code>readOnlyRootFilesystem</code>, <code>/tmp</code> emptyDir", "쓰기는 데이터 볼륨과 임시 디렉터리로만"],
        ["<code>readinessProbe /readyz</code>", "정책 번들이 만료·폐기되어 실행이 거부되면 503이 되어 트래픽에서 빠집니다"],
        ["<code>terminationGracePeriodSeconds: 45</code>", "런타임은 종료 시 진행 중 연산을 최대 30초 기다립니다(<code>closing_seconds</code>)"],
        ["<code>replicas: 1</code>", "처음에는 1로 시작합니다. 늘려도 Pod마다 독립 볼륨이므로 안전하지만, 감사·저널이 Pod별로 흩어집니다. 감사는 중앙 저장소(E2 PostgreSQL)를 권합니다"]])
    + "<h2>번들 갱신</h2><p>번들은 7일 뒤 soft 만료, 14일 뒤 hard 만료입니다(예제 값). 만료 전에 발급자가 버전을 올려 서명하고 Secret을 바꾼 뒤 Pod를 재시작합니다.</p>" + shell("uv run python issue_bundle.py issuer keys 2\nkubectl -n support-agent create secret generic support-agent-keys --from-file=keys/ \\\n  --dry-run=client -o yaml | kubectl apply -f -\nkubectl -n support-agent rollout restart statefulset/support-agent"))

P5 = doc("dep", "배포", "P5. AWS (ECR + EKS)", "AWS에서는 ECR에 이미지를 올리고, EKS에서 EBS 볼륨을 쓰는 StatefulSet으로 실행합니다. P4의 매니페스트를 그대로 쓰고 스토리지와 이미지 주소만 바꿉니다.",
    unverified("이 문서를 만든 환경에는 AWS 계정과 자격 증명이 없어 아래 <code>aws</code>·<code>eksctl</code> 명령은 실행하지 않았습니다. EKS용 StorageClass와 StatefulSet 매니페스트만 Kubernetes v1.30 API 서버에 서버 dry-run으로 통과시켰습니다. <code>&lt;ACCOUNT_ID&gt;</code>, <code>&lt;REGION&gt;</code>은 계정 번호와 리전으로 바꿉니다.")
    + "<h2>선택한 구성과 이유</h2>" + table(["선택", "이유"], [
        ["EKS + EBS(gp3, ReadWriteOnce)", "블록 볼륨이라 <code>flock</code>과 <code>fsync</code>가 로컬 파일시스템처럼 동작합니다"],
        ["EFS를 쓰지 않음", "EFS는 NFS입니다. 프레임워크의 전제(로컬 POSIX 파일시스템)를 벗어납니다"],
        ["Fargate를 쓰지 않음", "EKS Fargate는 EBS 볼륨을 붙일 수 없어 영속 저널을 둘 곳이 없습니다"],
        ["ECS를 쓴다면", "EC2 시작 유형에 EBS를 붙인 태스크 하나당 볼륨 하나로 같은 원칙을 지킵니다(이 문서에서는 다루지 않음)"]])
    + "<h2>절차</h2><ol class='steps plainsteps'>"
    + "<li>ECR 저장소를 만들고 이미지를 올립니다." + shell("aws ecr create-repository --repository-name support-agent --image-scanning-configuration scanOnPush=true\naws ecr get-login-password --region <REGION> | docker login --username AWS --password-stdin <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com\ndocker tag support-agent:0.1.0 <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/support-agent:0.1.0\ndocker push <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/support-agent:0.1.0") + "</li>"
    + "<li>EBS CSI 드라이버가 있는 클러스터를 준비합니다." + shell("eksctl create cluster --name support --region <REGION> --nodes 2 --with-oidc\neksctl create addon --cluster support --name aws-ebs-csi-driver --region <REGION> \\\n  --service-account-role-arn <EBS_CSI_ROLE_ARN>") + "<p class='expect'>EBS CSI 드라이버에는 IAM 역할이 필요합니다(<code>AmazonEBSCSIDriverPolicy</code>). 노드 역할에는 ECR 읽기 권한이 있어야 합니다.</p></li>"
    + "<li>암호화된 gp3 StorageClass를 만듭니다. <code>reclaimPolicy: Retain</code>이라 StatefulSet을 지워도 저널 볼륨이 남습니다." + snippet(file_text(os.path.join(DEP, "aws", "storageclass-gp3.yaml")), "text", "storageclass-gp3.yaml") + "</li>"
    + "<li>P4의 StatefulSet에서 이미지 주소와 <code>storageClassName</code>만 바꾼 파일을 씁니다." + shell("diff k8s/statefulset.yaml aws/statefulset-eks.yaml", "28c28\n<           image: support-agent:0.1.0\n---\n>           image: <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/support-agent:0.1.0\n80a81\n>         storageClassName: gp3-encrypted") + "</li>"
    + "<li>네임스페이스, Secret, 매니페스트를 P4와 같은 순서로 적용합니다." + shell("kubectl apply -f aws/storageclass-gp3.yaml -f aws/statefulset-eks.yaml", "storageclass.storage.k8s.io/gp3-encrypted created (server dry run)\nstatefulset.apps/support-agent created (server dry run)") + "</li>"
    + "<li>외부 노출은 AWS Load Balancer Controller의 Ingress(ALB)나 API Gateway를 앞에 두고 TLS와 인증을 거기서 처리합니다. Pod의 Service는 클러스터 내부용(ClusterIP)으로 둡니다.</li></ol>"
    + "<h2>비밀 관리</h2><ul class='plain'><li>서비스 키를 AWS Secrets Manager에 두고 Secrets Store CSI Driver로 <code>/run/secrets/agent</code>에 마운트할 수 있습니다. 이때도 발급자 개인키(<code>bundle.pem</code>)는 서비스 계정이 읽을 수 없는 별도 위치에 둡니다.</li><li>Receipt 키를 바꾸면 기존 Receipt는 무효가 되지만 수명이 5분이라 영향이 짧습니다. 앵커 키를 바꾸면 기존 저널을 열 수 없으므로 볼륨과 함께 바꿉니다.</li></ul>")

P6 = doc("dep", "배포", "P6. 운영 점검표", "운영 전에 확인할 항목입니다. 각 항목의 근거는 README의 보안 전제와 알려진 한계입니다.",
    "<h2>점검 항목</h2>" + table(["영역", "확인할 것", "근거"], [
        ["구성", "<code>/readyz</code>의 <code>posture</code>가 <code>secure</code>이고 <code>disabled</code>가 비어 있는지", "개발 구성은 공개 키와 휘발성 저널을 씀"],
        ["정책", "번들 soft 만료 전 갱신 절차와 담당자. hard 만료 후에는 신규 실행이 거부됨", "<code>PolicyHolder</code>의 만료 처리"],
        ["키", "발급자 키가 서비스 환경에 없는지. 키 보관·폐기 절차", "서명 키를 쥔 쪽이 곧 권한"],
        ["저장소", "로컬 블록 볼륨(EBS 등)인지, NFS가 아닌지. Pod당 볼륨 하나인지", "단일 호스트·로컬 POSIX·flock 전제"],
        ["백업", "데이터 볼륨 스냅숏 주기. 앵커와 저널을 같은 시점으로 복원", "앵커와 저널이 어긋나면 열기 거부"],
        ["재시작 시간", "저널이 커지면 재시작이 느려짐. 볼륨 교체 주기 계획", "상태 로그·저널을 처음부터 다시 읽음"],
        ["실행 ID", "요청마다 고유한 실행 ID를 쓰는지", "영속 저널의 효과 ID 중복 거부"],
        ["감사", "감사 저장소 실패 시 요청이 막히는 것을 모니터링하는지", "SECURE의 fail-closed"],
        ["관측", "OTel로 실행·블록·연산 span과 <code>agent.events</code> 지표를 수집하는지", "E3"],
        ["상한", "<code>max_open_runs</code>(기본 1024) 초과 시 <code>run_capacity_exceeded</code>. 앞단 동시성 제한과 맞추기", "<code>RuntimeLimits</code>"],
        ["격리", "같은 프로세스에 신뢰할 수 없는 코드를 두지 않음", "인프로세스 격리 없음"]])
    + "<h2>관련 문서</h2><ul class='plain'><li><a href='#p1'>P1. 운영 구성</a>: 키, 번들, 보호 상태</li><li><a href='#p4'>P4. Kubernetes</a>: 볼륨 권한과 프로브</li><li><a href='#e2'>E2. PostgreSQL</a>: 중앙 감사 저장소</li><li><a href='#e3'>E3. OpenTelemetry</a>: 관측</li><li><a href='#c2'>C2</a>~<a href='#c5'>C5</a>: 각 통제가 보장하는 것과 보장하지 않는 것</li></ul>")

ext_rows = [
    ["모델·조회 어댑터", "<code>async (content: bytes, operation: Operation) -&gt; bytes</code>", "<code>Runtime.local(adapters={경로: 어댑터})</code>. dict 함수는 <code>json_adapter(fn)</code>", "P1의 <code>support_model</code>"],
    ["블록 프로바이더", "<code>ModelProvider(name, complete)</code>, <code>SearchProvider</code>, <code>MasterProvider</code>, <code>SqlProvider(name, query)</code> 등", "<code>Runtime.development(providers=[...])</code>, 블록 인자", "E2의 <code>postgres_source</code>"],
    ["도구", "<code>@register(resource, action, *, encode, decode, recovery)</code>", "<code>registered=[...]</code>", "튜토리얼 A4"],
    ["검증기", "<code>verifier_id</code>, <code>verifier_version</code>, <code>dimension_id</code>, <code>async verify(calls, subject, evidence)</code>. 선택 속성 <code>method</code>, <code>independent_of_generator</code>", "<code>verifiers=[...]</code>", "튜토리얼 A3"],
    ["정책", "<code>PolicyLayer</code>(요구 차원·허용/금지 권한·수정 허용·사람 검토), 서명된 <code>PolicyBundle</code>", "<code>policy_layers=</code> 또는 <code>SecurityConfig(policy_holder=)</code>", "P1"],
    ["커널 규칙", "<code>(operation: Operation) -&gt; str | None</code>. 문자열이면 그 사유로 거부", "<code>Runtime.local(rules=[...])</code>", ""],
    ["권한 디렉터리", "<code>permissions_of(principal) -&gt; frozenset[Permission]</code>", "<code>SecurityConfig(principal_directory=)</code>", "P1의 <code>StaticDirectory</code>"],
    ["감사 저장소", "<code>append(event: AuditEvent) -&gt; None</code>. 실패는 <code>AuditUnavailable</code>", "<code>Runtime.local(audit=)</code>", "E2의 <code>PostgresAuditSink</code>"],
    ["감사 관측자", "<code>observe(event: AuditEvent) -&gt; None</code>. 예외는 무시됨", "<code>observers=[...]</code>", "E3의 <code>OtelBridge</code>"],
    ["트레이스 연결", "<code>link(run_id, operation_id, parent_operation_id) -&gt; (trace_id, span_id) | None</code>, 선택 <code>activate(run_id, operation_id)</code>", "<code>Runtime.local(trace_link=)</code>", "E3"],
    ["결과 관측자", "<code>observe_result(observation)</code>. 개발 구성 전용", "<code>result_observers=[...]</code>", ""],
    ["효과 저널", "<code>begin</code>, <code>append</code>, <code>state_of</code>, <code>meta_of</code>, <code>history</code>, <code>unfinished</code>", "<code>Runtime.local(journal=)</code>", "<code>FileEffectJournal</code>"],
    ["앵커·카운터", "<code>HeadAnchor.load/record</code>, <code>MonotonicCounter</code>", "<code>FileEffectJournal(anchor=)</code>, <code>FileHeadAnchor(counter=)</code>", "P1"],
    ["진단 보관", "<code>put(key, value)</code>, <code>get(key)</code>", "<code>Runtime.local(diagnostic_records=)</code>", "<code>JsonRecordStore</code>"],
    ["외부 SDK 요청 검사", "<code>(described: Mapping) -&gt; None</code>. 거부는 <code>RequestRefused</code>", "<code>MediatedHttp(resource, inspect=)</code>", "<code>Ruleset</code>, <code>examples/seams</code>"],
    ["LangChain", "<code>LangChainModel</code>, <code>LangChainTool</code>, <code>MediatedChatModel</code>, <code>mediated_tool</code>", "<code>providers=[...]</code>", "<code>motif.agent.ext.langchain</code>"]]
E1 = doc("ext", "확장", "E1. 확장점", "프레임워크를 바꾸지 않고 기능을 붙이는 자리입니다. 모두 Protocol(구조적 타입)이라 상속 없이 메서드만 맞추면 됩니다.",
    "<h2>확장점 목록</h2>" + table(["확장점", "구현할 형태", "넘기는 곳", "예"], ext_rows)
    + "<h2>확장을 만들 때의 규칙</h2><ul class='plain'><li>확장(<code>motif.agent.ext</code>, <code>motif.agent.bridge</code>)은 <code>motif.agent.sdk</code>를 가져오지 않습니다. 컨텍스트는 <code>motif.agent.core.effects.MediatedContext</code>로 받습니다. 앱 코드에서 만드는 확장은 이 제약이 없습니다.</li><li>감사 저장소는 SECURE에서 실패하면 실행을 막습니다. 일시 장애에 재시도하지 말고 <code>AuditUnavailable</code>을 올리세요. 재시도는 기록 순서를 흐립니다.</li><li>관측자와 트레이스 연결은 실패해도 실행이 바뀌지 않게 설계되어 있습니다. 반대로 실행을 막아야 하는 검사는 관측자가 아니라 커널 규칙이나 검증기로 넣습니다.</li><li>감사 이벤트에는 payload·프롬프트·응답이 없습니다. 확장이 이를 다시 모으려 하지 마세요. 본문이 필요하면 <code>motif.agent.ext.replay.Recorder</code>를 씁니다.</li><li>장수 객체(런타임, 저장소)에 실행별 항목을 쌓지 마세요. 상한 없는 컨테이너는 메모리 상한 규칙 위반입니다.</li></ul>")

pg_schema = file_text(os.path.join(PG, "schema.sql"))
E2 = doc("ext", "확장", "E2. PostgreSQL 연동", "PostgreSQL을 두 곳에 붙입니다. <code>query_sql</code> 블록의 SQL 소스와 감사 저장소입니다. 로컬 PostgreSQL 16 서버와 psycopg 3.3에서 실행해 확인했습니다.",
    "<h2>스키마와 역할</h2><p>프레임워크의 정책 검사와 별도로 DB 권한에서도 막히게 역할을 나눕니다. 질의용 역할은 열 단위 SELECT와 읽기 전용 트랜잭션만, 감사용 역할은 INSERT만 가집니다.</p>" + snippet(pg_schema, "text", "schema.sql")
    + shell("psql -h 127.0.0.1 -p 55432 -U postgres -v ON_ERROR_STOP=1 -f schema.sql")
    + "<h2>query_sql용 SQL 소스</h2><p><code>SqlProvider(name, query)</code>의 <code>query</code>는 <code>SqlQuery(sql, maximum_rows, parameters)</code>를 받아 <code>{\"columns\": [...], \"rows\": [[...]]}</code>를 돌려줍니다. 행 수는 <code>maximum_rows</code>를 넘으면 안 되므로 <code>fetchmany</code>로 자릅니다. 값은 스칼라만 허용되므로 <code>numeric</code> 등은 문자열로 바꿉니다.</p>"
    + snippet(file_text(os.path.join(PG, "pg_sql.py")), "python", "pg_sql.py") + snippet(file_text(os.path.join(PG, "run_query_sql.py")), "python", "run_query_sql.py")
    + shell("uv run --with 'psycopg[binary]>=3.2' python run_query_sql.py", "('customer', 'total') (('kim', '129000.00'), ('park', '87000.00'))\nblocks/query_sql/service.py: sql: column_not_allowed\nblocks/query_sql/service.py: sql: not_a_select, limit_missing_or_too_large")
    + "<p>정책을 우회해 DB에 직접 붙어도 역할 권한이 막습니다.</p>" + shell("psql ... -U agent_reader -c \"select card_number from orders limit 1\"\npsql ... -U agent_reader -c \"update orders set total=0 where id=1\"", "ERROR:  permission denied for table orders\nERROR:  cannot execute UPDATE in a read-only transaction")
    + "<h2>감사 저장소</h2><p><code>AuditSink</code>는 <code>append(event)</code> 하나입니다. 레코드는 <code>audit_record(event)</code>로 만들면 JSONL 저장소와 같은 형식이 됩니다. 실패는 <code>AuditUnavailable</code>로 올립니다.</p>"
    + snippet(file_text(os.path.join(PG, "pg_audit.py")), "python", "pg_audit.py")
    + "<p>P1의 <code>build_runtime(..., audit=PostgresAuditSink(dsn))</code>로 넘깁니다.</p>" + snippet(file_text(os.path.join(PG, "run_pg_audit.py")), "python", "run_pg_audit.py")
    + shell("uv run --with 'psycopg[binary]>=3.2' python run_pg_audit.py pg-run-1\npsql ... -At -c \"select event_type, count(*) from audit_events where run_id like 'pg-run-1%' group by 1 order by 1\"",
        "pg-run-1 release ok\nblock.completed|2\nblock.started|2\neffect.transitioned|4\noperation.authorized|2\noperation.completed|2\nrelease.decided|1\nrun.completed|1\nrun.started|1\nverification.completed|1")
    + "<h3>DB가 기록을 거부하면</h3><p>INSERT 권한을 회수하고 실행하면 첫 이벤트에서 실행이 막히고 어떤 도구 효과도 실행되지 않습니다(저널 줄 수 변화 없음).</p>"
    + shell("psql ... -c \"REVOKE INSERT ON audit_events FROM agent_audit\"\nuv run --with 'psycopg[binary]>=3.2' python run_pg_audit.py pg-run-2", "pg-run-2 AuditWriteFailed sdk/audit.py: append: the audit sink did not record run.started")
    + "<h2>운영 주의</h2><ul class='plain'><li><code>append</code>는 동기 호출이고 이벤트 루프 스레드에서 불립니다. 이벤트마다 DB 왕복 지연이 요청 지연에 더해집니다(요청 한 번에 이벤트 약 16개). 지연이 문제면 같은 호스트의 JSONL 저장소를 쓰고 별도 수집기로 옮깁니다.</li><li>연결이 끊기면 연결을 버리고 다음 이벤트에서 다시 연결합니다. 끊긴 순간의 이벤트는 실패로 처리되어 그 실행은 막힙니다.</li><li>감사 저장소는 위변조 방지 로그가 아닙니다. 테이블에 UPDATE·DELETE 권한을 주지 마세요.</li><li><code>query_sql</code>은 <code>parameters</code>를 넘길 수 있지만, 열 제한이 있는 정책에서는 파라미터 표현이 거부될 수 있습니다. 이 예제는 파라미터 없이 검증했습니다.</li></ul>")

otel_setup = file_text(os.path.join(OT, "otel_setup.py"))
collector_excerpt = file_text(os.path.join(OT, "collector_excerpt.txt"))
E3 = doc("ext", "확장", "E3. OpenTelemetry 연동", "감사 이벤트를 OTel span과 지표로 내보냅니다. OTel Collector 0.104를 띄우고 OTLP HTTP로 실제 전송해 확인했습니다.",
    "<h2>무엇이 나가나</h2>" + table(["종류", "이름", "단위"], [
        ["span", "<code>agent.run</code>", "실행 하나(루트)"], ["span", "<code>agent.block &lt;노드 ID&gt;</code>", "블록"], ["span", "<code>agent.operation &lt;종류:자원.동작&gt;</code>", "모델·도구 호출"],
        ["span", "<code>agent.verification &lt;차원&gt;</code>", "검증"], ["span event", "<code>effect.transitioned</code>, <code>release.decided</code> 등", "span 안의 이벤트"],
        ["지표", "<code>agent.events</code>", "이벤트 수(counter)"], ["지표", "<code>agent.operation.duration</code>", "연산 시간(histogram, 초)"]])
    + "<h2>설치와 설정</h2><ol class='steps plainsteps'><li>선택 의존성 <code>otel</code>과 OTel SDK, OTLP 내보내기 패키지를 설치합니다. 저장소에서는 다음과 같이 하고, 이미지에서는 P3의 wheelhouse에 이 패키지들의 휠을 함께 받아 둡니다." + shell("uv sync --extra otel\nuv pip install opentelemetry-sdk opentelemetry-exporter-otlp-proto-http") + "<p class='expect'>이 문서의 검증은 <code>uv run --with opentelemetry-exporter-otlp-proto-http</code>로 임시 설치해 실행했습니다.</p></li>"
    + "<li>TracerProvider와 MeterProvider를 만들고 <code>OtelBridge</code>에 넘깁니다." + snippet(otel_setup, "python", "otel_setup.py") + "</li>"
    + "<li>브리지를 <code>observers</code>와 <code>trace_link</code>에 <b>함께</b> 넘깁니다. 그래야 감사 기록의 <code>trace_id</code>가 span과 같아지고, 어댑터 안의 HTTP 계측 span이 연산 span의 자식이 됩니다." + snippet("runtime = build_runtime(data, keys, observers=(bridge,), trace_link=bridge)", "python") + "</li>"
    + "<li>Collector 설정입니다(검증용 debug 출력)." + snippet(file_text(os.path.join(OT, "collector.yaml")), "text", "collector.yaml") + shell("docker run -d --name otelcol -p 4318:4318 \\\n  -v $PWD/collector.yaml:/etc/otelcol/config.yaml:ro otel/opentelemetry-collector:0.104.0") + "</li>"
    + "<li>실행합니다." + snippet(file_text(os.path.join(OT, "run_otel.py")), "python", "run_otel.py") + shell("uv run --with 'opentelemetry-exporter-otlp-proto-http>=1.27' python run_otel.py", "release ok\ntrace ids in audit: ['e46f7f0e1341bd393e0a31ec16e5a232']\nopen spans after run: 0") + "</li></ol>"
    + "<h2>Collector가 받은 것</h2><p>같은 실행의 Collector 출력 발췌입니다. 감사 기록의 <code>trace_id</code>와 span의 Trace ID가 같습니다.</p>" + snippet(collector_excerpt, "text", "docker logs otelcol (발췌)")
    + "<h2>운영 주의</h2><ul class='plain'><li>브리지는 감사 이벤트의 속성(<code>attributes</code>)을 모두 <code>agent.attr.*</code> span 속성으로 내보냅니다. 감사 이벤트에는 payload가 없지만, 앱이 고른 식별자(실행 ID, 효과 ID, 노드 이름)는 그대로 나갑니다.</li><li>실행 종료 이벤트가 오기 전까지 실행별 span을 열어 둡니다. 종료 이벤트가 없는 실행이 쌓이면 <code>max_open_runs</code>(기본 1024)에서 오래된 실행을 닫습니다. <code>runtime.run</code>으로 연 실행은 항상 종료 이벤트가 있습니다.</li><li>브리지가 예외를 던져도 감사 기록과 결정은 바뀌지 않습니다. 경고 로그만 남습니다.</li><li>k8s에서는 <code>OTEL_EXPORTER_OTLP_ENDPOINT</code>를 Collector 서비스 주소로 설정합니다. 위 <code>otel_setup.py</code>가 이 변수를 읽습니다.</li></ul>")


def short_signature(text):
    for prefix in ("motif.agent.sdk.runtime.", "collections.abc.", "typing.", "motif.agent.blocks.repository.model.", "motif.agent.blocks.repository.search.", "motif.agent.blocks.repository.sql.", "motif.agent.blocks.repository.master.", "decimal.", "datetime."):
        text = text.replace(prefix, "")
    return text


def block_page(entry):
    verifiers = entry["verifiers"] or []
    ver_rows = [[f"<code>{E(v['name'])}</code>", f"<code>{E(v['signature'])}</code>"] for v in verifiers]
    contract = entry["response_contract"]
    contract_html = "<p>외부 응답 계약이 없습니다.</p>" if contract is None else snippet(contract if isinstance(contract, str) else json.dumps(contract, ensure_ascii=False, indent=2), "text", "응답 JSON 형태")
    body = (
        "<h2>개요</h2>" + table(["항목", "내용"], [["역할(role)", f"<code>{E(entry['role'])}</code>"], ["외부 호출", E(entry["external_call"])], ["가져오기", f"<code>from motif.agent.blocks.{E(entry['name'] if entry['name'] != 'classify_batch' else 'classify')} import {E(entry['name'])}</code>"]])
        + "<h2>시그니처</h2>" + snippet(short_signature(entry["signature"]), "python")
        + "<h2>외부 응답 계약</h2>" + contract_html
        + "<h2>짝 검증기</h2>" + (table(["검증기", "생성자"], ver_rows) if ver_rows else "<p>짝 검증기가 없습니다.</p>")
        + "<h2>실패</h2><p>" + E(entry["failure"]) + "</p>"
        + "<h2>실행 예제</h2>" + snippet(entry["example"].rstrip("\n"), "python", f"{entry['name']}.py") + shell(f"uv run python {entry['name']}.py", entry["output"].rstrip("\n"))
        + '<a class="next" href="#blocks">← 표준 블록 목록</a>'
    )
    return doc("ref", "표준 블록", E(entry["name"]), E(entry["description"]), body)


BLOCK_VIEWS = {f"b-{e['name']}": block_page(e) for e in BLOCKS}
BLOCK_TITLES = {f"b-{e['name']}": e["name"] for e in BLOCKS}
catalog_rows = "".join(
    f'<tr data-q="{E((e["name"] + " " + e["description"] + " " + e["external_call"] + " " + " ".join(v["name"] for v in e["verifiers"] or [])).lower())}"><td><a href="#b-{e["name"]}"><code>{E(e["name"])}</code></a></td><td>{E(e["description"])}</td><td>{E(e["external_call"])}</td><td>{", ".join("<code>" + E(v["name"]) + "</code>" for v in e["verifiers"] or []) or "—"}</td></tr>'
    for e in BLOCKS)
BLOCKS_INDEX = doc("ref", "레퍼런스", "D6. 표준 블록", "<code>motif.agent.blocks</code>의 22개 블록입니다. 블록마다 시그니처, 외부 응답 계약, 짝 검증기, 실패 조건, 실제로 실행한 예제와 출력이 있습니다.",
    "<h2>블록 목록</h2>"
    + '<div class="filters"><input type="search" id="bq" placeholder="블록 이름·설명·검증기로 검색" aria-label="블록 검색"></div>'
    + '<div class="tablewrap"><table id="btable"><thead><tr><th>블록</th><th>하는 일</th><th>외부 호출</th><th>짝 검증기</th></tr></thead><tbody>' + catalog_rows + "</tbody></table></div>"
    + "<h2>모든 블록의 공통 규칙</h2><ul class='plain'><li>프롬프트, 라벨, 규칙, 질문 문구는 모두 호출 인자입니다. 프레임워크는 문구를 갖지 않습니다.</li><li>모델을 쓰는 블록은 응답이 계약과 다르면 블록 전용 예외(<code>SdkError</code> 하위)를 내고, <code>attempts</code>만큼 같은 요청을 다시 보냅니다. 오류 내용을 모델에 돌려주지는 않습니다. 임베딩·재정렬·문서 파싱·guardrail 판정기는 재시도가 없습니다.</li><li>인자가 맞지 않으면 <code>ValueError</code>입니다.</li><li>짝 검증기는 <code>dimension_id</code>를 생성자로 받고, 앱이 그 차원을 레지스트리에 등록합니다. 블록을 거치지 않은 값도 송출 단계에서 다시 검사합니다.</li><li>요약처럼 프롬프트만 다른 작업은 <code>generate</code>를 앱의 <code>@block(role=...)</code>으로 감쌉니다.</li><li>예제의 모델·검색·파서는 <code>Scripted</code>나 작은 함수로 대체했습니다. <code>parse_document</code>, <code>rerank</code>는 실제 pymupdf·docling·cross-encoder 없이 가짜 공급자로 실행했습니다.</li></ul>")

EXTRA_VIEWS = {"c0": ARCH, "p1": P1, "p2": P2, "p3": P3, "p4": P4, "p5": P5, "p6": P6, "e1": E1, "e2": E2, "e3": E3, "blocks": BLOCKS_INDEX}
EXTRA_TITLES = {"c0": "C0. 아키텍처", "p1": "P1. 운영 구성", "p2": "P2. FastAPI 서비스", "p3": "P3. Docker", "p4": "P4. Kubernetes", "p5": "P5. AWS (EKS)", "p6": "P6. 운영 점검표", "e1": "E1. 확장점", "e2": "E2. PostgreSQL", "e3": "E3. OpenTelemetry", "blocks": "D6. 표준 블록"}
