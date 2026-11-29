import asyncio
from pathlib import Path

from examples.deploy.secure_runtime import PRINCIPAL, build_runtime
from examples.deploy.support_agent import support_agent


async def main() -> None:
    runtime = build_runtime(Path("data"), Path("keys"))
    report = runtime.security_report()
    print(report.posture.value)
    for state in report.protections:
        print(state.protection.value, state.status.value)
    async with runtime.run("check-1", PRINCIPAL) as ctx:
        result = await support_agent(ctx, "제 번호 010-1234-5678, 연차는 며칠인가요?")
    print(result.decision.value, result.reason, result.content.decode() if result.content else None)


asyncio.run(main())
