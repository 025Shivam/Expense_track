const axios = require('axios');

async function testBackend() {
    try {
        console.log('Testing backend connection...');
        
        // Test GET expenses
        console.log('\n1. Testing GET /api/expenses');
        const getResponse = await axios.get('http://127.0.0.1:3000/api/expenses');
        console.log('✓ GET successful:', getResponse.data.length, 'expenses found');
        
        // Test POST expense
        console.log('\n2. Testing POST /api/expenses');
        const postData = {
            description: 'Test expense from script',
            amount: 50.00
        };
        const postResponse = await axios.post('http://127.0.0.1:3000/api/expenses', postData);
        console.log('✓ POST successful:', postResponse.data);
        
        // Test ML service
        console.log('\n3. Testing ML service');
        const mlResponse = await axios.post('http://127.0.0.1:5000/predict', {
            description: 'coffee at starbucks'
        });
        console.log('✓ ML service working:', mlResponse.data);
        
        console.log('\n✅ All tests passed!');
        
    } catch (error) {
        console.error('❌ Test failed:', error.message);
        if (error.response) {
            console.error('Response status:', error.response.status);
            console.error('Response data:', error.response.data);
        }
    }
}

testBackend();
