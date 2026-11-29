QS = os.path.join(EXAMPLES, "quickstart")

QS_SVG = """
<figure class="diagram"><svg viewBox="0 0 1000 540" role="img" aria-label="퀵스타트 아키텍처">
<defs><marker id="ahq" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs>
<rect x="736" y="20" width="248" height="440" rx="12" class="g-app"/>
<text x="752" y="44" class="t-h">Langfuse v3 스택</text>
<rect x="20" y="226" width="140" height="64" rx="8" class="bx"/><text x="90" y="254" class="t-c">개발자 · curl</text><text x="90" y="274" class="t-s">127.0.0.1:8080</text>
<rect x="210" y="40" width="210" height="66" rx="8" class="bx"/><text x="315" y="66" class="t-c">keys-init (1회)</text><text x="315" y="88" class="t-s">키 생성 · 번들 서명·갱신</text>
<rect x="210" y="190" width="210" height="136" rx="8" class="bx hl"/><text x="315" y="218" class="t-c">agent :8080</text><text x="315" y="242" class="t-s">SECURE 런타임 · FastAPI</text><text x="315" y="262" class="t-s">효과 저널 (agent-data)</text><text x="315" y="282" class="t-s">/v1/answer · /readyz</text><text x="315" y="302" class="t-s">read-only · uid 10001</text>
<rect x="210" y="410" width="210" height="66" rx="8" class="bx"/><text x="315" y="436" class="t-c">evaluator (1회)</text><text x="315" y="458" class="t-s">골든셋 실행 → gate</text>
<rect x="480" y="100" width="200" height="66" rx="8" class="bx"/><text x="580" y="126" class="t-c">otel-collector :4318</text><text x="580" y="148" class="t-s">traces → Langfuse</text>
<rect x="480" y="300" width="200" height="86" rx="8" class="bx"/><text x="580" y="326" class="t-c">postgres</text><text x="580" y="348" class="t-s">agent.audit_events</text><text x="580" y="368" class="t-s">langfuse DB</text>
<rect x="480" y="440" width="200" height="56" rx="8" class="bx"/><text x="580" y="466" class="t-c">eval-reports 볼륨</text><text x="580" y="484" class="t-s">report.md · gate.json</text>
<rect x="756" y="60" width="208" height="60" rx="8" class="bx"/><text x="860" y="86" class="t-c">langfuse-web :3000</text><text x="860" y="106" class="t-s">UI · OTLP 수신</text>
<rect x="756" y="136" width="208" height="60" rx="8" class="bx"/><text x="860" y="162" class="t-c">langfuse-worker</text><text x="860" y="182" class="t-s">비동기 처리</text>
<rect x="756" y="236" width="208" height="56" rx="8" class="bx"/><text x="860" y="260" class="t-c">redis</text><text x="860" y="279" class="t-s">큐 · 캐시</text>
<rect x="756" y="306" width="208" height="56" rx="8" class="bx"/><text x="860" y="330" class="t-c">clickhouse</text><text x="860" y="349" class="t-s">트레이스 분석 저장소</text>
<rect x="756" y="376" width="208" height="56" rx="8" class="bx"/><text x="860" y="400" class="t-c">minio</text><text x="860" y="419" class="t-s">이벤트 버킷</text>
<path d="M160 258 H206" class="ar" marker-end="url(#ahq)"/>
<path d="M315 106 V186" class="ar dash" marker-end="url(#ahq)"/><text x="324" y="150" class="t-s2">agent-keys :ro</text>
<path d="M420 226 C450 226 450 133 476 133" class="ar" marker-end="url(#ahq)"/><text x="436" y="176" class="t-s2">OTLP</text>
<path d="M680 133 C712 133 712 90 752 90" class="ar" marker-end="url(#ahq)"/><text x="690" y="104" class="t-s2">basic auth</text>
<path d="M420 290 C450 290 450 330 476 330" class="ar" marker-end="url(#ahq)"/><text x="432" y="322" class="t-s2">INSERT</text>
<path d="M315 410 V330" class="ar" marker-end="url(#ahq)"/><text x="324" y="374" class="t-s2">HTTP · X-Request-Id</text>
<path d="M420 443 C450 443 450 370 476 370" class="ar" marker-end="url(#ahq)"/><text x="432" y="420" class="t-s2">SELECT</text>
<path d="M420 462 H476" class="ar" marker-end="url(#ahq)"/>
<path d="M736 350 H684" class="ar dash" marker-end="url(#ahq)"/><text x="690" y="342" class="t-s2">langfuse DB</text>
</svg><figcaption>실선은 요청·데이터 흐름, 점선은 볼륨·DB 공유입니다. 앱 쪽에서 Redis·ClickHouse·MinIO를 직접 쓰지 않습니다. 셋 다 Langfuse가 씁니다.</figcaption></figure>
"""

QS_PS = """NAME             STATUS
postgres         Up (healthy)
redis            Up (healthy)
clickhouse       Up (healthy)
minio-init       Exited (0)
minio            Up
keys-init        Exited (0)
langfuse-web     Up (healthy)
langfuse-worker  Up
otel-collector   Up
agent            Up (healthy)
evaluator        Exited (0)"""

QS_EVAL = """annual-leave: release
phone-in-question: release
contact-leak: block
exported 48 audit records to /reports/20261128T145832/audit.jsonl
...
## 요구사항 추적
| R1 | 1 | 1 |
| R2 | 1 | 1 |
| R3 | 1 | 1 |
## 게이트
통과
examples/quickstart/evaluate.py: gate: exit 0, reports in /reports/20261128T145832"""

QUICKSTART = doc("dep", "배포", "Q. docker compose 퀵스타트", "명령 하나로 SECURE 에이전트와 감사 DB, 관측(OTel → Langfuse), 평가까지 함께 띄웁니다. 코드는 examples 저장소의 <code>examples/quickstart</code>입니다.",
    "<h2>실행</h2>"
    + shell("cd examples/quickstart\ndocker compose up -d\ndocker compose ps -a", QS_PS)
    + "<p>처음 빌드는 PyPI에서 의존성을 받습니다. 끝나면 평가 작업이 한 번 돌고 종료 코드로 게이트 결과를 남깁니다.</p>"
    + shell("docker compose logs evaluator", QS_EVAL)
    + "<h2>아키텍처</h2>" + QS_SVG
    + table(["서비스", "하는 일"], [
        ["<code>agent</code>", "배포 예제의 SECURE 런타임 + Postgres 감사 저장소(fail-closed) + OTel 브리지. 시연 모델은 질문에 \"담당자\"가 있으면 이메일을 흘려 차단 동작을 보여 줍니다"],
        ["<code>postgres</code>", "<code>agent</code> DB의 <code>audit_events</code>와 Langfuse DB. <code>agent_audit</code>는 INSERT만, <code>agent_eval</code>은 SELECT만 가집니다"],
        ["<code>otel-collector</code>", "OTLP를 받아 트레이스를 Langfuse로 보냅니다. 지표는 로그로만 남깁니다"],
        ["Langfuse v3", "<code>langfuse-web</code>·<code>langfuse-worker</code>와 그 저장소(Redis, ClickHouse, MinIO). 조직·프로젝트·API 키·관리자 계정을 환경 변수로 미리 만듭니다"],
        ["<code>keys-init</code>", "서비스 키와 서명된 정책 번들을 만듭니다. 번들이 soft 만료(7일)를 넘었으면 다음 버전으로 다시 서명합니다"],
        ["<code>evaluator</code>", "골든셋을 HTTP로 실행하고 감사 기록을 Postgres에서 내보내 <code>agent-evaluation</code>으로 채점·게이트합니다"]])
    + "<h2>기동 순서와 생명주기</h2>"
    + table(["단계", "서비스", "다음 단계로 가는 조건"], [
        ["1", "postgres, redis, clickhouse", "healthcheck 통과"],
        ["2", "minio-init, keys-init", "성공 종료(<code>service_completed_successfully</code>)"],
        ["3", "langfuse-web, langfuse-worker, minio", "web의 <code>/api/public/health</code> 통과"],
        ["4", "otel-collector", "시작됨"],
        ["5", "agent", "<code>/readyz</code> 200: SECURE이고 감사 DB에 연결됨"],
        ["6", "evaluator", "한 번 실행 후 게이트 결과로 종료"]])
    + "<ul class='plain'><li><b>재시작:</b> 상시 서비스는 <code>unless-stopped</code>, 1회 작업은 <code>no</code>입니다.</li>"
    "<li><b>종료:</b> <code>agent</code>는 30초 안에 저널을 닫고, OTel을 비우고, 감사 연결을 닫습니다.</li>"
    "<li><b>데이터:</b> <code>docker compose down</code>은 볼륨을 남깁니다. 다시 올리면 키·저널·감사·Langfuse 데이터가 이어집니다. <code>down -v</code>는 모두 지웁니다.</li></ul>"
    + "<h2>확인하기</h2>"
    + shell("curl -s localhost:8080/readyz\ncurl -s -X POST localhost:8080/v1/answer -H 'Content-Type: application/json' \\\n  -H 'X-Request-Id: demo-1' -d '{\"question\":\"연차는 며칠인가요?\"}'",
            '{"posture":"secure","policy":"bundle:support-policy@1","execution_denied":false,"disabled":[],"audit_reachable":true}\n{"run_id":"req-demo-1","decision":"release","reason":"ok","answer":"규정: 연차휴가는 입사 1년 후 15일이 부여된다.","diagnostics":[]}')
    + "<p>Langfuse(<code>http://localhost:3000</code>, <code>admin@example.com</code> / <code>quickstart-password</code>)에서 요청마다 <code>agent.run</code> 트레이스가 보입니다.</p>"
    + image("lf_traces.jpg", "Langfuse 트레이스 목록", "평가 3건과 직접 보낸 요청이 각각 트레이스 하나가 됩니다.")
    + image("lf_trace.jpg", "차단된 실행의 트레이스", "<code>contact-leak</code> 케이스. 검증 span이 ERROR이고 실행 속성에 <code>decision: block</code>이 남습니다. 프롬프트·응답 본문은 보내지 않으므로 Input·Output은 비어 있습니다.")
    + "<h2>운영 시나리오 (직접 확인함)</h2>"
    + table(["상황", "결과"], [
        ["같은 <code>X-Request-Id</code>로 다시 요청", "409 <code>duplicate_request</code>. <code>agent</code>를 재시작한 뒤에도 같습니다(영속 저널)"],
        ["<code>X-Request-Id</code> 형식 오류", "422 <code>invalid_request_id</code>"],
        ["Postgres 중지", "<code>/readyz</code> 503(<code>audit_reachable: false</code>), 요청은 500 <code>AuditWriteFailed</code>. DB가 돌아오면 자동 복구"],
        ["<code>docker compose run --rm evaluator</code>", "새 배치로 다시 평가. 게이트 통과(exit 0)"],
        ["<code>down</code> 후 <code>up</code>", "<code>keys-init</code>은 \"keys current\", 평가 통과, Langfuse 트레이스 누적"]])
    + "<h2>설정</h2><p><code>.env.example</code>을 <code>.env</code>로 복사해 바꿉니다. 기본값은 로컬 시연용입니다.</p>"
    + table(["변수", "쓰임"], [
        ["<code>AGENT_PORT</code>, <code>LANGFUSE_PORT</code>", "호스트 포트(127.0.0.1에만 열림)"],
        ["<code>*_PASSWORD</code>", "Postgres·감사·평가 역할, Redis, ClickHouse, MinIO 비밀번호"],
        ["<code>LANGFUSE_PUBLIC_KEY</code>, <code>LANGFUSE_SECRET_KEY</code>", "Langfuse 프로젝트 키. Collector가 같은 값으로 인증합니다"],
        ["<code>LANGFUSE_ENCRYPTION_KEY</code>, <code>LANGFUSE_SALT</code>, <code>LANGFUSE_NEXTAUTH_SECRET</code>", "Langfuse 암호화·세션 값. 운영에서는 반드시 바꿉니다"],
        ["<code>PIP_NO_INDEX</code>", "1이면 <code>wheels/</code>의 휠로만 오프라인 빌드"]])
    + "<h2>한계</h2><ul class='plain'>"
    "<li>번들 hard 만료(14일)를 넘기면 <code>agent</code>가 새 실행을 거부합니다. <code>docker compose up</code>으로 <code>keys-init</code>을 다시 돌리세요.</li>"
    "<li>Langfuse v3는 더 이상 기능 업데이트가 없다고 안내합니다(v4 출시). 이 구성은 v3로 확인했습니다.</li>"
    "<li>모델은 시연용입니다. 실제 모델은 <code>build_runtime(model=...)</code>로 넣습니다(P1).</li>"
    "<li>컨테이너 스택의 기동 자체는 자동 시험에 들어 있지 않습니다. 위 결과는 이 문서를 만들며 직접 띄워 확인한 것입니다.</li></ul>")
