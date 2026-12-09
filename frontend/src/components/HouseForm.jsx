function HouseForm({ formData, setFormData, onPredict, loading }) {
    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData((prev) => ({ ...prev, [name]: value }));
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        onPredict(formData);
    };

    return (
        <form onSubmit={handleSubmit}>
            <div className="form-group">
                <label htmlFor="bedrooms">Bedrooms:</label>
                <input
                    type="number"
                    id="bedrooms"
                    name="bedrooms"
                    value={formData.bedrooms}
                    onChange={handleChange}
                />
            </div>
            <div className="form-group">
                <label htmlFor="bathrooms">Bathrooms:</label>
                <input
                    type="number"
                    id="bathrooms"
                    name="bathrooms"
                    value={formData.bathrooms}
                    onChange={handleChange}
                />
            </div>
            <div className="form-group">
                <label htmlFor="sqft_living">Square Feet Living:</label>
                <input
                    type="number"
                    id="sqft_living"
                    name="sqft_living"
                    value={formData.sqft_living}
                    onChange={handleChange}
                />
            </div>
            <button type="submit" disabled={loading}>
                {loading ? "Predicting..." : "Predict Price"}
            </button>
        </form>
    );
}