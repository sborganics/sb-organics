#!/bin/bash
# Double-click this file to start the local site server.
# A Terminal window will open and serve the site at http://localhost:8000
# Close the Terminal window when you're done to stop the server.

cd "$(dirname "$0")"
echo ""
echo "======================================================"
echo "  SB Organics — starting local site server"
echo "======================================================"
echo ""
echo "  Opening http://localhost:8000 in your browser..."
echo "  Leave this window open while you're viewing the site."
echo "  Close this window when you're done."
echo ""
echo "======================================================"
echo ""
sleep 1
open "http://localhost:8000"
python3 -m http.server 8000
