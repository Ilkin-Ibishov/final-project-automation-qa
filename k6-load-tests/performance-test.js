import http from 'k6/http';
import { check, sleep } from 'k6';

// Performance test configuration - focused on specific workflows
export const options = {
    stages: [
        { duration: '30s', target: 5 },   // Ramp up to 5 users
        { duration: '1m', target: 10 },   // Ramp up to 10 users
        { duration: '2m', target: 20 },   // Ramp up to 20 users
        { duration: '1m', target: 20 },   // Stay at 20 users
        { duration: '30s', target: 0 },   // Ramp down to 0 users
    ],
    thresholds: {
        http_req_duration: ['p(95)<4000'], // 95% of requests should be below 4s
        http_req_failed: ['rate<0.02'],    // Error rate should be below 2%
    },
};

const BASE_URL = 'https://automationexercise.com';

export default function() {
    const params = {
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
    };

    // Simulate user registration workflow
    const timestamp = Date.now();
    const userData = {
        name: `PerfTestUser_${timestamp}`,
        email: `perftest_${timestamp}@example.com`,
        password: 'PerfTestPass123!',
        title: 'Mr',
        birth_date: '15',
        birth_month: '1',
        birth_year: '1990',
        firstname: 'Perf',
        lastname: 'Test',
        company: 'Performance Test Company',
        address1: '123 Performance Test Street',
        country: 'United States',
        zipcode: '12345',
        state: 'California',
        city: 'Los Angeles',
        mobile_number: '9876543210'
    };

    // Step 1: Create account
    const registerResponse = http.post(`${BASE_URL}/api/createAccount`, userData, params);
    check(registerResponse, {
        'registration completes within 3s': (r) => r.timings.duration < 3000,
        'registration returns success status': (r) => r.status === 200 || r.status === 201,
    });

    sleep(1);

    // Step 2: Get user details
    const userDetailsResponse = http.get(`${BASE_URL}/api/getUserDetailByEmail?email=${userData.email}`);
    check(userDetailsResponse, {
        'user details retrieved within 2s': (r) => r.timings.duration < 2000,
        'user details returns success status': (r) => r.status === 200,
    });

    sleep(1);

    // Step 3: Search for products
    const searchTerms = ['Dress', 'Top', 'Blue'];
    const randomSearchTerm = searchTerms[Math.floor(Math.random() * searchTerms.length)];
    
    const searchData = {
        search_product: randomSearchTerm
    };
    const searchResponse = http.post(`${BASE_URL}/api/searchProduct`, searchData, params);
    check(searchResponse, {
        'product search completes within 2s': (r) => r.timings.duration < 2000,
        'product search returns success status': (r) => r.status === 200,
    });

    sleep(1);

    // Step 4: Get all products
    const productsResponse = http.get(`${BASE_URL}/api/productsList`);
    check(productsResponse, {
        'products list retrieved within 2s': (r) => r.timings.duration < 2000,
        'products list returns success status': (r) => r.status === 200,
    });

    sleep(1);

    // Step 5: Clean up - delete account
    const deleteData = {
        email: userData.email,
        password: userData.password
    };
    const deleteResponse = http.delete(`${BASE_URL}/api/deleteAccount`, deleteData, params);
    check(deleteResponse, {
        'account deletion completes within 3s': (r) => r.timings.duration < 3000,
        'account deletion returns success status': (r) => r.status === 200,
    });

    sleep(1);
} 