from sqlalchemy import text
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
import logging


from app.database import get_db
from app.routes import products_router

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title='Product API',
    description='API para gestion de productos',
    version='1.0.0',
    docs_url='/docs',
    redoc_url='/redoc'
)

@app.middleware('http')
async def log_requests(request: Request, call_next):
    logger.info(f'Request: {request.method} {request.url}')
    print(f'Request: {request.method} {request.url}')
    response = await call_next(request)
    logger.info(f'Response status: {response.status_code}')
    print(f'Response status: {response.status_code}')
    return response


app.include_router(products_router)

@app.get('/')
def root():
    return {
        'message': 'Welcome to Product API',
        'docs': '/docs',
        'version': '1.0.0'
    }

@app.get('/health')
def health_check():
    return {
        'status':'healthy'
    }

@app.get('/health/db')
def database_health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text('select 1'))
        return {
            'status': 'healthy',
            'database': 'connected'
        }
    except Exception as e:
        logger.error(f'Database health check failed: {e}')
        raise HTTPException(
            status_code=503,
            detail={'status':'unhealthy','database':'disconnected', 'error': str(e)}
        )


def init_db():
    from app.database import SessionLocal
    from app.models import Product

    db = SessionLocal()
    try:
        count = db.query(Product).count()
        logger.info(f'Current products in database: {count}')
        if count == 0:
            initial_products = [
                Product(name='Phone', description='Budget phone', price=99.99, quantity=50),
                Product(name='Laptop', description='Work laptop', price=599.99, quantity=30),
                Product(name='Pen', description='Writing pen', price=1.99, quantity=100),
                Product(name='Table', description='Office table', price=149.99, quantity=20),
            ]

            for product in initial_products:
                db.add(product)

            db.commit()
            logger.info('Database initialized with sample products.')

    except Exception as e:
        logger.error(f'Error initializing database: {str(e)}')
        db.rollback()
    finally:
        db.close()


init_db()