public class Member
{
    public int MemberId { get; }
    public string Name { get; }

    public Member(int memberId, string name)
    {
        MemberId = memberId;
        Name = name;
    }
}
