import http from 'k6/http';
import { check } from 'k6';

export const options = {
  stages: [
    { duration: '20s', target: 20 },
    { duration: '30s', target: 50 },
    { duration: '2m', target: 100 },
    { duration: '10s', target: 0 },
  ],
};

export default function () {
  const payload = JSON.stringify({
    tenure_months: Math.floor(Math.random() * 100),
    monthly_charges: 20 + Math.random() * 150,
    contract: "month-to-month",
    internet_service: "fiber",
    support_calls: Math.floor(Math.random() * 10)
  });

  const res = http.post(
    __ENV.BASE_URL + '/predict',
    payload,
    { headers: { 'Content-Type': 'application/json' } }
  );

  check(res, { 'status is 200': r => r.status === 200 });
}
