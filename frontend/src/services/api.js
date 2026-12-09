import axios from 'axios';

const API = axios.create({
    baseURL: "http://127.0.0.1:8000",
    headers: {
        'Content-Type': 'application/json'
    }
});

// House price prediction API 
export const predictHousePrice = async (houseData) => {
    try {
        const response = await API.post('/predict', houseData);
        return response.data;
    } catch (error) {
        console.error("Error predicting house price:", error);
        throw error;
    }
};