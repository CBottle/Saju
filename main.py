"""
사주 보기 웹 애플리케이션
FastAPI + Jinja2 템플릿
"""
import os
from datetime import datetime
from typing import Optional
from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from dotenv import load_dotenv

from utils.saju_calculator import (
    calculate_saju, get_saju_text, get_compatible_zodiacs
)
from utils.llm_client import LLMClient
from utils.prompts import (
    get_basic_analysis_prompt,
    get_compatibility_analysis_prompt,
    CATEGORY_PROMPTS,
    CATEGORY_NAMES,
    CATEGORY_EMOJIS
)

# 환경변수 로드
load_dotenv()

# FastAPI 앱 생성
app = FastAPI(title="사주보기 - AI 명리학 상담")

# 세션 미들웨어 추가
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-this-in-production")
app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)

# Static 파일과 템플릿 설정
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# LLM 클라이언트 초기화
def get_llm_client() -> LLMClient:
    """LLM 클라이언트 가져오기"""
    default_llm = os.getenv("DEFAULT_LLM", "claude")
    return LLMClient(provider=default_llm)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """랜딩 페이지"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/input", response_class=HTMLResponse)
async def input_form(request: Request):
    """정보 입력 페이지"""
    return templates.TemplateResponse("input.html", {"request": request})


@app.post("/analyze")
async def analyze(
    request: Request,
    name: str = Form(...),
    birth_year: int = Form(...),
    birth_month: int = Form(...),
    birth_day: int = Form(...),
    birth_hour: int = Form(...),
    gender: str = Form(...),
    calendar_type: str = Form(...)
):
    """
    사주 분석 시작
    사용자 정보를 받아 세션에 저장하고 기본 분석 수행
    """
    try:
        # 음력 입력시 처리 (간단히 알림만 - 실제 변환은 복잡)
        if calendar_type == "lunar":
            # 실제 프로덕션에서는 음력->양력 변환 라이브러리 필요
            pass

        # 사주 계산
        saju_data = calculate_saju(birth_year, birth_month, birth_day, birth_hour, gender)

        # 기본 분석 생성
        llm = get_llm_client()
        saju_text = get_saju_text(saju_data)
        prompt = get_basic_analysis_prompt(saju_text, name)
        basic_analysis = llm.generate_sync(prompt, max_tokens=2000)

        # 세션에 저장
        request.session["name"] = name
        request.session["saju_data"] = saju_data
        request.session["saju_text"] = saju_text
        request.session["basic_analysis"] = basic_analysis

        # 결과 페이지로 리다이렉트
        return RedirectResponse(url="/result", status_code=303)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"분석 중 오류 발생: {str(e)}")


@app.get("/result", response_class=HTMLResponse)
async def result(request: Request):
    """기본 사주 분석 결과 페이지"""
    name = request.session.get("name")
    saju_data = request.session.get("saju_data")
    basic_analysis = request.session.get("basic_analysis")

    if not name or not saju_data:
        return RedirectResponse(url="/input")

    return templates.TemplateResponse("result.html", {
        "request": request,
        "name": name,
        "saju_data": saju_data,
        "basic_analysis": basic_analysis,
        "categories": CATEGORY_NAMES,
        "emojis": CATEGORY_EMOJIS
    })


@app.get("/category/{category}", response_class=HTMLResponse)
async def category_analysis(request: Request, category: str):
    """카테고리별 상세 분석"""
    name = request.session.get("name")
    saju_data = request.session.get("saju_data")
    saju_text = request.session.get("saju_text")

    if not name or not saju_data:
        return RedirectResponse(url="/input")

    if category not in CATEGORY_PROMPTS:
        raise HTTPException(status_code=404, detail="카테고리를 찾을 수 없습니다.")

    # 세션에 이미 분석 결과가 있는지 확인
    session_key = f"analysis_{category}"
    analysis = request.session.get(session_key)

    if not analysis:
        # 새로 분석 생성
        llm = get_llm_client()
        gender = saju_data['birth_info']['gender']

        if category in ['love', 'marriage']:
            prompt = CATEGORY_PROMPTS[category](saju_text, name, gender)
        else:
            prompt = CATEGORY_PROMPTS[category](saju_text, name)

        analysis = llm.generate_sync(prompt, max_tokens=2500)

        # 세션에 저장
        request.session[session_key] = analysis

    return templates.TemplateResponse("category.html", {
        "request": request,
        "name": name,
        "category": category,
        "category_name": CATEGORY_NAMES[category],
        "emoji": CATEGORY_EMOJIS[category],
        "analysis": analysis,
        "all_categories": CATEGORY_NAMES,
        "all_emojis": CATEGORY_EMOJIS
    })


@app.get("/compatibility", response_class=HTMLResponse)
async def compatibility(request: Request):
    """궁합 분석 페이지"""
    name = request.session.get("name")
    saju_data = request.session.get("saju_data")
    saju_text = request.session.get("saju_text")

    if not name or not saju_data:
        return RedirectResponse(url="/input")

    # 세션에 이미 분석 결과가 있는지 확인
    compatibility_analysis = request.session.get("compatibility_analysis")

    if not compatibility_analysis:
        # 궁합 분석 생성
        llm = get_llm_client()
        gender = saju_data['birth_info']['gender']
        zodiac_index = saju_data['zodiac']['index']

        # 잘 맞는 띠 계산
        compatible = get_compatible_zodiacs(zodiac_index)
        compatible_zodiacs = compatible['best']

        prompt = get_compatibility_analysis_prompt(saju_text, name, gender, compatible_zodiacs)
        compatibility_analysis = llm.generate_sync(prompt, max_tokens=3000)

        # 세션에 저장
        request.session["compatibility_analysis"] = compatibility_analysis
        request.session["compatible_zodiacs"] = compatible

    compatible = request.session.get("compatible_zodiacs")

    return templates.TemplateResponse("compatibility.html", {
        "request": request,
        "name": name,
        "my_zodiac": saju_data['zodiac']['korean'],
        "compatible_zodiacs": compatible,
        "analysis": compatibility_analysis
    })


@app.get("/new")
async def new_reading(request: Request):
    """새로운 사주 보기 (세션 초기화)"""
    request.session.clear()
    return RedirectResponse(url="/")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
