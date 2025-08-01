import http from 'k6/http';
import { check, sleep } from 'k6';

// Smoke test configuration - 1-5 users
export const options = {
    stages: [
        { duration: '30s', target: 1 },  // Ramp up to 1 user
        { duration: '1m', target: 1 },   // Stay at 1 user
        { duration: '30s', target: 5 },  // Ramp up to 5 users
        { duration: '1m', target: 5 },   // Stay at 5 users
        { duration: '30s', target: 0 },  // Ramp down to 0 users
    ],
    thresholds: {
        http_req_duration: ['p(95)<3000'], // 95% of requests should be below 3s
        http_req_failed: ['rate<0.1'],     // Error rate should be below 10%
    },
};

const BASE_URL = 'https://automationexercise.com';

export default function() {
    // Test 1: Homepage loading
    const homeResponse = http.get(BASE_URL);
    check(homeResponse, {
        'homepage status is 200': (r) => r.status === 200,
        'homepage loads within 3s': (r) => r.timings.duration < 3000,
        'homepage contains expected content': (r) => r.body.includes('AutomationExercise'),
    });

    sleep(1);

    // Test 2: Products API endpoint
    const productsResponse = http.get(`${BASE_URL}/api/productsList`);
    check(productsResponse, {
        'products API status is 200': (r) => r.status === 200,
        'products API loads within 2s': (r) => r.timings.duration < 2000,
        'products API returns JSON': (r) => r.headers['Content-Type'].includes('application/json') || r.body.includes('products'),
    });

    sleep(1);

    // Test 3: Search API endpoint
    const searchData = {
        search_product: 'Dress'
    };
    const searchResponse = http.post(`${BASE_URL}/api/searchProduct`, searchData);
    check(searchResponse, {
        'search API status is 200': (r) => r.status === 200,
        'search API loads within 2s': (r) => r.timings.duration < 2000,
    });

    sleep(1);

    // Test 4: Products page
    const productsPageResponse = http.get(`${BASE_URL}/products`);
    check(productsPageResponse, {
        'products page status is 200': (r) => r.status === 200,
        'products page loads within 3s': (r) => r.timings.duration < 3000,
        'products page contains products': (r) => r.body.includes('All Products'),
    });

    sleep(1);
} 