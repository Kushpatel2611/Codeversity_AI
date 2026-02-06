import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

export interface BrandData {
    brand_name: string;
    summary: string;
    key_offerings: string[];
}

export const analyzeUrl = async (url: string): Promise<BrandData> => {
    try {
        const response = await axios.post(`${API_BASE_URL}/analyze-url`, { url });
        return response.data;
    } catch (error) {
        if (axios.isAxiosError(error) && error.response) {
            throw new Error(error.response.data.detail || "Failed to analyze URL");
        }
        throw new Error("Network error or server unavailable");
    }
};

export const generateImage = async (brand_name: string, tagline: string = "", theme: string = "blue"): Promise<string> => {
    try {
        const response = await axios.post(`${API_BASE_URL}/generate-image`, { brand_name, tagline, theme });
        return response.data.image;
    } catch (error) {
        console.error("Image generation failed", error);
        return "";
    }
};
