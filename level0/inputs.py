REQUIREMENTS = """
This is a customer support AI agent for a banking application.

It answers customer queries about:

- account balances
- transaction history
- refund requests

The agent handles sensitive customer financial data
and personal information.
"""



ARCHITECTURE = """
- GPT-4o based agent
- PostgreSQL customer database
- Response latency must be below 2 seconds
- Deployed in US and Germany
- Logs all conversations for auditing
"""



TOOLS = """
get_account_balance(customer_id)

get_transactions(customer_id, date_range)

process_refund(customer_id, amount)

send_email(customer_id, message)

search_knowledge_base(query)
"""