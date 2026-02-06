import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

export interface BrandData {
    brand_name: string;
    primary_color: string;
    secondary_color: string;
    tone: string[];
    audience: string;
    products: string[];
    keywords: string[];
}

export interface CopyResponse {
    caption: string;
    hashtags: string[];
    cta: string;
}

export interface CampaignDay {
    day: number;
    angle: string;
    image_prompt: {
        positive_prompt: string;
        resolution: string;
    };
    video_config: {
        video_style: string;
        duration: number;
    };
    copy: CopyResponse;
}

export interface CampaignResponse {
    brand_data: BrandData;
    calendar: CampaignDay[];
}

export const generateCampaign = async (url: string): Promise<CampaignResponse> => {
    try {
        const response = await axios.post(`${API_BASE_URL}/generate-campaign`, { url });
        return response.data;
    } catch (error) {
        if (axios.isAxiosError(error) && error.response) {
            throw new Error(error.response.data.detail || "Failed to generate campaign");
        }
        throw new Error("Network error or server unavailable");
    }
};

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
