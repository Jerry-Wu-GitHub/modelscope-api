import asyncio
from pprint import pprint

from dotenv import load_dotenv
load_dotenv()
from modelscope_api.models import StudioClient
from modelscope_api.models import ModelScopeClient
from modelscope_api.exceptions import ModelScopeException

from _common import logger, log_passed


async def test_studio(studio_client: StudioClient):
    """
    测试创空间接口。
    """
    logger.info("==== Test Studio ====")

    logger.info("查询创空间信息")
    studio = studio_client.get_studio("JerryWuModelScope/gradio_test")
    studio_info = await studio.get_info()
    logger.info(studio_info)

    logger.info("部署创空间")
    studio_runtime_info = await studio.deploy(timeout=30)
    pprint(studio_runtime_info)

    await asyncio.sleep(20)

    logger.info("查看日志")
    logs_info = await studio.get_logs("build")
    pprint(logs_info)

    log_passed("Studio Test")


async def main():
    async with ModelScopeClient() as client:
        await test_studio(client.studio)


if __name__ == '__main__':
    asyncio.run(main())
