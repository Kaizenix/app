from fastapi import APIRouter, HTTPException, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from models import ProfileData
from database import get_database

router = APIRouter(prefix="/api/profile", tags=["profile"])

@router.get("/", response_model=ProfileData)
async def get_profile(db: AsyncIOMotorDatabase = Depends(get_database)):
    """Get profile information"""
    try:
        # Try to get profile from database first
        profile_doc = await db.profile.find_one({})
        
        if profile_doc:
            return ProfileData(**profile_doc)
        else:
            # Return default profile data if not found in database
            default_profile = ProfileData(
                name="Ifal Fahri A",
                title="Frontend Developer - Backend Developer - Design Dreamer",
                description="Hi, I'm Ifal Fahri A, A designer and developer studying Intermediate Engineering. Mainly focused on Web Development and UI/UX Design. I love creating intuitive and visually appealing stuff like this.",
                skills=[
                    "Next.js", "React", "TypeScript", "Framer Motion", 
                    "Webflow", "UI/UX Design", "Backend Development", 
                    "MongoDB", "FastAPI", "Modern CSS"
                ],
                social_links={
                    "linkedin": "https://www.linkedin.com/in/ifalfahri/",
                    "github": "https://github.com/ifalfahri",
                    "portfolio": "https://ifal.me"
                }
            )
            
            # Save default profile to database
            await db.profile.insert_one(default_profile.dict())
            return default_profile
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving profile: {str(e)}")

@router.put("/", response_model=ProfileData)
async def update_profile(
    profile_data: ProfileData,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Update profile information"""
    try:
        # Update or insert profile
        await db.profile.replace_one(
            {},  # Empty filter to replace the single profile document
            profile_data.dict(),
            upsert=True
        )
        return profile_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating profile: {str(e)}")