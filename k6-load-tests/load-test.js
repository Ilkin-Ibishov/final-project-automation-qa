import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate } from 'k6/metrics';

// Custom metrics
const errorRate = new Rate('errors');

// Load test configuration - 10-100 users
export const options = {
    stages: [
        { duration: '1m', target: 10 },   // Ramp up to 10 users
        { duration: '2m', target: 25 },   // Ramp up to 25 users
        { duration: '3m', target: 50 },   // Ramp up to 50 users
        { duration: '2m', target: 75 },   // Ramp up to 75 users
        { duration: '3m', target: 100 },  // Ramp up to 100 users
        { duration: '2m', target: 100 },  // Stay at 100 users
        { duration: '1m', target: 0 },    // Ramp down to 0 users
    ],
    thresholds: {
        http_req_duration: ['p(95)<5000'], // 95% of requests should be below 5s
        http_req_failed: ['rate<0.05'],    // Error rate should be below 5%
        errors: ['rate<0.05'],             // Custom error rate
    },
};

const BASE_URL = 'https://automationexercise.com';

export default function() {
    const params = {
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
    };

    // Test 1: Homepage loading (most common user action)
    const homeResponse = http.get(BASE_URL);
    const homeCheck = check(homeResponse, {
        'homepage status is 200': (r) => r.status === 200,
        'homepage loads within 5s': (r) => r.timings.duration < 5000,
        'homepage contains expected content': (r) => r.body.includes('AutomationExercise'),
    });
    errorRate.add(!homeCheck);

    sleep(1);

    // Test 2: Products API endpoint (backend load)
    const productsResponse = http.get(`${BASE_URL}/api/productsList`);
    const productsCheck = check(productsResponse, {
        'products API status is 200': (r) => r.status === 200,
        'products API loads within 3s': (r) => r.timings.duration < 3000,
        'products API returns data': (r) => r.body.includes('products'),
    });
    errorRate.add(!productsCheck);

    sleep(1);

    // Test 3: Search functionality (user interaction)
    const searchTerms = ['Dress', 'Top', 'Blue', 'Women', 'Men'];
    const randomSearchTerm = searchTerms[Math.floor(Math.random() * searchTerms.length)];
    
    const searchData = {
        search_product: randomSearchTerm
    };
    const searchResponse = http.post(`${BASE_URL}/api/searchProduct`, searchData, params);
    const searchCheck = check(searchResponse, {
        'search API status is 200': (r) => r.status === 200,
        'search API loads within 3s': (r) => r.timings.duration < 3000,
    });
    errorRate.add(!searchCheck);

    sleep(1);

    // Test 4: User registration simulation (heavy operation)
    if (Math.random() < 0.1) { // 10% of requests
        const timestamp = Date.now();
        const userData = {
            name: `LoadTestUser_${timestamp}`,
            email: `loadtest_${timestamp}@example.com`,
            password: 'LoadTestPass123!',
            title: 'Mr',
            birth_date: '15',
            birth_month: '1',
            birth_year: '1990',
            firstname: 'Load',
            lastname: 'Test',
            company: 'Load Test Company',
            address1: '123 Load Test Street',
            country: 'United States',
            zipcode: '12345',
            state: 'California',
            city: 'Los Angeles',
            mobile_number: '9876543210'
        };

        const registerResponse = http.post(`${BASE_URL}/api/createAccount`, userData, params);
        const registerCheck = check(registerResponse, {
            'registration API status is 200 or 201': (r) => r.status === 200 || r.status === 201,
            'registration API loads within 5s': (r) => r.timings.duration < 5000,
        });
        errorRate.add(!registerCheck);

        // Clean up - delete the test account
        if (registerResponse.status === 200 || registerResponse.status === 201) {
            const deleteData = {
                email: userData.email,
                password: userData.password
            };
            http.delete(`${BASE_URL}/api/deleteAccount`, deleteData, params);
        }
    }

    sleep(1);

    // Test 5: Products page (UI load)
    const productsPageResponse = http.get(`${BASE_URL}/products`);
    const productsPageCheck = check(productsPageResponse, {
        'products page status is 200': (r) => r.status === 200,
        'products page loads within 5s': (r) => r.timings.duration < 5000,
        'products page contains products': (r) => r.body.includes('All Products'),
    });
    errorRate.add(!productsPageCheck);

    sleep(1);

    // Test 6: Contact page (form submission simulation)
    if (Math.random() < 0.05) { // 5% of requests
        const contactData = {
            name: 'Load Test Contact',
            email: 'loadtest@example.com',
            subject: 'Load Test Subject',
            message: 'This is a load test message for performance testing.'
        };

        const contactResponse = http.post(`${BASE_URL}/contact_us`, contactData, params);
        const contactCheck = check(contactResponse, {
            'contact form status is 200': (r) => r.status === 200,
            'contact form loads within 5s': (r) => r.timings.duration < 5000,
        });
        errorRate.add(!contactCheck);
    }

    sleep(1);
} 