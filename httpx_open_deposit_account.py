import time
import httpx

client = httpx.Client(
    base_url= "http://localhost:8003"
)

create_user_payload = {
  "email": f"user.{time.time()}@example.com",
  "lastName": "string",
  "firstName": "string",
  "middleName": "string",
  "phoneNumber": "string"
}

create_user_response = client.post(url="/api/v1/users", json=create_user_payload)
create_user_response_data = create_user_response.json()
user_id = create_user_response_data.get('user').get('id')

open_deposit_account_payload = {
    "userId": user_id
}

open_deposit_account_response = client.post(url="/api/v1/accounts/open-deposit-account", json=open_deposit_account_payload)
open_deposit_account_response_data = open_deposit_account_response.json()

print(f"Open deposit: {open_deposit_account_response_data}")
print(f"Status code: {open_deposit_account_response.status_code}")