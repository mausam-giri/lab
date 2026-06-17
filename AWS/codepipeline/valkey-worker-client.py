import os
import logging
import redis

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def check_cache():
    """Connects to a cache endpoint, agnostic of whether it is Redis or Valkey."""
    
    # Read generic environment variables
    host = os.getenv("CACHE_HOST", "localhost")
    port = int(os.getenv("CACHE_PORT", 6379))
    password = os.getenv("CACHE_PASSWORD", None)
    
    logger.info(f"Attempting to connect to Cache at {host}:{port}...")
    
    try:
        # We use the redis client, but this works perfectly for Valkey endpoints too
        client = redis.Redis(
            host=host,
            port=port, 
            password=password,
            ssl=True,               # Required for ElastiCache Serverless
            ssl_cert_reqs=None,     # Bypasses strict cert verification  
            decode_responses=True
        )
        
        # Test basic connectivity
        client.ping()
        
        # Test Write/Read
        client.set("generic_test_item", "Data fetched successfully from the cache!")
        item = client.get("generic_test_item")
        
        logger.info(f"SUCCESS - Connected and fetched item: '{item}'")
        
    except Exception as e:
        logger.error(f"FAILED - Cache connection error: {e}")

if __name__ == "__main__":
    print("--- Starting Generic Cache Check ---")
    check_cache()
    print("--- Check Completed ---")