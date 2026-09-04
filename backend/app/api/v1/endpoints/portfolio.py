from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.sql_models import Project, Experience, Skill, SystemTradeoff
from app.core.portfolio_data import PORTFOLIO_PROJECTS, PORTFOLIO_EXPERIENCES, PORTFOLIO_SKILLS, PORTFOLIO_TRADEOFFS

router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


@router.get("/projects")
async def get_projects(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(Project).order_by(Project.display_order.asc()))
        projects = result.scalars().all()
        if projects:
            return projects
    except Exception as e:
        print(f"DB error fetching projects (using fallback): {e}")
    return PORTFOLIO_PROJECTS


@router.get("/experiences")
async def get_experiences(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(Experience).order_by(Experience.start_date.desc()))
        experiences = result.scalars().all()
        if experiences:
            return experiences
    except Exception as e:
        print(f"DB error fetching experiences (using fallback): {e}")
    return PORTFOLIO_EXPERIENCES


@router.get("/skills")
async def get_skills(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(Skill))
        skills = result.scalars().all()
        if skills:
            return skills
    except Exception as e:
        print(f"DB error fetching skills (using fallback): {e}")
    return PORTFOLIO_SKILLS


@router.get("/tradeoffs")
async def get_tradeoffs(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(SystemTradeoff))
        tradeoffs = result.scalars().all()
        if tradeoffs:
            return tradeoffs
    except Exception as e:
        print(f"DB error fetching tradeoffs (using fallback): {e}")
    return PORTFOLIO_TRADEOFFS

