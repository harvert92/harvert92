# Help Desk Lab — Application cannot connect

**Training ticket HD-001** (invented evidence)

A user can connect to the local network but cannot open a work application by name. The problem began recently. The gateway responds, and a test to the known service IP and port succeeds. Name resolution fails.

## Work the ticket

1. Ask what the user was doing, what error they saw, when it started and whether others are affected.
2. Confirm the expected application name from approved documentation.
3. Read the IP configuration and verify the expected DNS resolver.
4. Compare the name lookup with the known service IP and port. Run the synthetic case:

   ```sh
   python network_lab.py --case dns-failure
   ```

5. Record why DNS is a reasonable lead and which evidence is still missing.
6. Escalate to the directory or network support team if the problem affects shared infrastructure. Follow approved procedures before changing settings.
7. Verify that the user can access the application again after the authorized correction.

## Ticket notes template

- Impact and urgency:
- Affected service:
- User-reported symptoms:
- Checks and results:
- Working hypothesis:
- Action taken or escalation:
- Verification result:

Do not include user credentials, raw device identifiers or customer details in a public practice submission.

## Interview practice

Explain why the gateway working does not confirm that DNS works. Describe how you would respond if the next user reported the same symptom.
