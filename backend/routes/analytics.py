from fastapi import APIRouter, HTTPException, Depends, Request
from motor.motor_asyncio import AsyncIOMotorDatabase
from models import AnalyticsEvent
from database import get_database
from datetime import datetime
import uuid

router = APIRouter(prefix="/api/analytics", tags=["analytics"])

@router.post("/visit")
async def track_visit(
    request: Request,
    page: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Track page visit"""
    try:
        # Get user agent from request headers
        user_agent = request.headers.get("user-agent", "Unknown")
        
        # Create analytics event
        event = AnalyticsEvent(
            timestamp=datetime.utcnow(),
            user_agent=user_agent,
            page=page,
            session_id=request.headers.get("session-id")
        )
        
        # Save to database
        await db.analytics.insert_one(event.dict())
        
        return {"status": "success", "message": "Visit tracked"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error tracking visit: {str(e)}")

@router.get("/stats")
async def get_analytics_stats(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get basic analytics statistics"""
    try:
        total_visits = await db.analytics.count_documents({})
        
        # Get visits by page
        pipeline = [
            {"$group": {"_id": "$page", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        page_stats = await db.analytics.aggregate(pipeline).to_list(None)
        
        return {
            "total_visits": total_visits,
            "page_stats": page_stats
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving stats: {str(e)}")