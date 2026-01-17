from fastapi import APIRouter, HTTPException, Request, status
from app.api.webhook.handlers import handle_pr_webhook

router = APIRouter(prefix="/webhook", tags=["webhook"])


@router.post("/pr_summary", status_code=status.HTTP_202_ACCEPTED)
async def pr_summary_webhook(request: Request):
    """
    Webhook endpoint for PR summary events

    Expects:
    - Header: X-GitCode-Event: Pull Request
    - Body: GitCode PR event payload
    """
    try:
        # Verify event type
        event_type = request.headers.get("X-GitCode-Event")
        if event_type != "Pull Request":
            raise HTTPException(status_code=400, detail="Invalid event type")

        # Get payload
        payload = await request.json()

        # Handle webhook
        result = await handle_pr_webhook(payload)

        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
