#!/bin/bash
QUEUE="agent_commands.queue"
RESULTS="agent_commands.results"

while true; do
if [ -s "$QUEUE" ]; then
CMD=$(head -n 1 "$QUEUE")
NOW=$(date)
echo "[$NOW] $CMD" >> "$RESULTS"
# Execute the command, append output and errors to results
eval "$CMD" >> "$RESULTS" 2>&1
echo "----" >> "$RESULTS"
# Remove the first line (executed command)
tail -n +2 "$QUEUE" > "${QUEUE}.tmp" && mv "${QUEUE}.tmp" "$QUEUE"
fi
sleep 2
done
