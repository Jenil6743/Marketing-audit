import json
import gspread
from google.oauth2.service_account import Credentials
from config import (
    GOOGLE_SHEETS_CREDENTIALS_FILE,
    GOOGLE_SHEETS_CREDENTIALS_JSON,
    GOOGLE_SHEETS_ID,
    GOOGLE_SHEETS_TAB,
    GOOGLE_SCOPES,
    SHEETS_HEADERS,
)


def _get_client() -> gspread.Client:
    if GOOGLE_SHEETS_CREDENTIALS_JSON:
        creds_dict = json.loads(GOOGLE_SHEETS_CREDENTIALS_JSON)
        creds = Credentials.from_service_account_info(creds_dict, scopes=GOOGLE_SCOPES)
    else:
        creds = Credentials.from_service_account_file(GOOGLE_SHEETS_CREDENTIALS_FILE, scopes=GOOGLE_SCOPES)
    return gspread.authorize(creds)


async def append_to_sheet(data: dict) -> bool:
    if not GOOGLE_SHEETS_ID:
        print("[Sheets] GOOGLE_SHEETS_ID not set — skipping.")
        return False

    try:
        client = _get_client()
        sheet  = client.open_by_key(GOOGLE_SHEETS_ID).worksheet(GOOGLE_SHEETS_TAB)

        row = [
            data.get("name",                ""),
            data.get("address",             ""),
            data.get("phone",               ""),
            data.get("website",             ""),
            data.get("category",            ""),
            data.get("average_rating",       0),
            data.get("total_reviews",        0),
            data.get("positive_reviews",     0),
            data.get("negative_reviews",     0),
            data.get("reply_rate",           0),
            data.get("reply_count",          0),
            data.get("business_info_score",  0),
            data.get("profile_score",        0),
            data.get("reputation_score",     0),
            data.get("engagement_score",     0),
            data.get("overall_score",        0),
            data.get("score_label",         ""),
            data.get("photos_count",         0),
            str(data.get("claimed_status", True)),
            data.get("audit_date",          ""),
        ]

        sheet.append_row(row, value_input_option="USER_ENTERED")
        print(f"[Sheets] Row appended for: {data.get('name')}")
        return True

    except Exception as e:
        import traceback
        traceback.print_exc()
        return False