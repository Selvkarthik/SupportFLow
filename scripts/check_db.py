import asyncio

import asyncpg  # type: ignore[import-untyped]

from app.core.config import settings


async def main() -> None:
    print("Target:", settings.database_url.render_as_string(hide_password=True))
    conn = await asyncpg.connect(
        host=settings.postgres_host,
        port=settings.postgres_port,
        user=settings.postgres_user,
        password=settings.postgres_password,
        database=settings.postgres_db,
    )
    print(await conn.fetchval("select version()"))
    await conn.close()


if __name__ == "__main__":
    asyncio.run(main())
