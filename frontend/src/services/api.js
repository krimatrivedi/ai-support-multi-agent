import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000';

export const sendQuery = async (query) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/support`, {
      query: query
    });
    return response.data;
  } catch (error) {
    console.error('Error sending query:', error);
    throw error;
  }
};
