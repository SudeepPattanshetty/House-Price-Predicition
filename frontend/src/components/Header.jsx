function Header() {

    return (
        <header className="header">
            <div className="logo">
                House Prediction App
            </div>

            <nav className="nav">
                <a href="/">Home</a>
                <a href="#predict">Predict</a>
                <a href="#about">About</a>
            </nav>
        </header>
    )
}

export default Header;