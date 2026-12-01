import asyncio
from pprint import pprint

from dotenv import load_dotenv
load_dotenv()
from modelscope_api.models import ModelScopeClient

from collection import test_collection
from magicube import test_magicube
from studio import test_studio
from user import test_user
from start_expired_studio_test import test_start_expired_studio
from _common import logger, log_passed



async def test():
    """
    测试全部
    """
    async with ModelScopeClient() as client:
        logger.info("登录……")
        user_info = await client.login()
        pprint(user_info)

        # await test_user(client.user)
        # await test_magicube(client.magicube)
        # await test_studio(client.studio)
        # await test_collection(client.collection)
        await test_start_expired_studio(client.studio)
        log_passed("All Tests")


if __name__ == '__main__':
    asyncio.run(test())
