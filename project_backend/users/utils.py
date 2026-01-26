from rest_framework.response import Response

# Blueprint for all my API Responses
def api_response(data=None, message="", success=True, status=200):
    """
    Standard API response format
    {
        "success": true,
        "message": "Optional message",
        "data": { ... }
    }
    """
    return Response(
        {
            "success": success,
            "message": message,
            "data": data
        },
        status=status
    )