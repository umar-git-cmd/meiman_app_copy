from fastapi import FastAPI
import uvicorn

from meiman_copy_app.api import users, service, category, meiman_house, meiman_house_image, region, auth
from meiman_copy_app.admin.setup import setup_admin

meiman_copy_app = FastAPI()
meiman_copy_app.include_router(users.user_router)
meiman_copy_app.include_router(service.service_router)
meiman_copy_app.include_router(category.category_router)
meiman_copy_app.include_router(meiman_house.meiman_house_router)
meiman_copy_app.include_router(meiman_house_image.meiman_house_image_router)
meiman_copy_app.include_router(region.region_router)
meiman_copy_app.include_router(auth.auth_router)


setup_admin(meiman_copy_app)




if __name__ == '__main__':
    uvicorn.run(meiman_copy_app, host='127.0.0.1', port=8001)