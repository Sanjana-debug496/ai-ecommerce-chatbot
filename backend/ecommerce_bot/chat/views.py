from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services.agent_setup import get_skincare


@api_view(['POST'])
def chat_view(request):
    try:
        user_message = request.data.get("message", "").strip()
        

        if not user_message:
            return Response({"reply": "Please enter a valid query."})
          # DEBUG: print the user message
        print("USER MESSAGE:", user_message)
        
        
        agent_executor = get_skincare()
        
        
        
    
        result = agent_executor.invoke({"input": user_message})
        
        # Extract the output - handle both string and list responses
        output = result.get("output")
        if isinstance(output, list) and len(output) > 0:
            # If output is a list of dicts (from Google Generative AI)
            ai_reply = output[0].get("text", str(output))
        elif isinstance(output, str):
            ai_reply = output
        else:
            ai_reply = str(output)

        print("AGENT REPLY:", ai_reply)

        return Response({"reply": ai_reply})
        
        
        
    except Exception as e:
        print("ERROR:", str(e))  
        return Response({
                "reply": str(e)  
            }, status=500)

   



        
         

